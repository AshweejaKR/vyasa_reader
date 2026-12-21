"""Read one allowed VyasaOnline HTML page; never execute or embed remote markup."""
import re
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

HOSTS = {"vyasaonline.com", "www.vyasaonline.com"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}
CONTENT_CLASSES = {"entry-content", "post-content", "chapter-content",
                   "chapter-body", "post-body", "translation-content"}
EXCLUDED = {"nav", "header", "footer", "aside", "script", "style", "noscript"}
EXCLUDED_CLASSES = {"comments-area", "comment-respond", "related-posts",
                    "post-navigation", "site-footer", "sidebar"}


class SourceError(Exception):
    """The requested page cannot safely be used as a Kannada HTML source."""


def source_url(url, base="https://www.vyasaonline.com/"):
    """Allow HTTPS website pages only, never PDFs, media, downloads or APIs."""
    try:
        parts = urlsplit(urljoin(base, url))
        if (parts.scheme != "https" or parts.hostname not in HOSTS
                or parts.username or parts.password or parts.port not in (None, 443)
                or any(parts.path.lower().endswith(s) for s in
                       (".pdf", ".zip", ".jpg", ".jpeg", ".png", ".doc", ".docx"))
                or parts.path.startswith(("/wp-content/", "/wp-json/", "/feed"))):
            return None
    except ValueError:
        return None
    return urlunsplit(("https", parts.netloc.lower(), parts.path or "/", "", ""))


class OnlySourceRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if source_url(newurl) is None:
            raise SourceError("Redirected outside the allowed website.")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch_html(url):
    if source_url(url) != url:
        raise SourceError("Invalid source address.")
    req = Request(url, headers={"User-Agent": "VyasaReader/1.1 (personal click-to-read)"})
    try:
        with build_opener(OnlySourceRedirects()).open(req, timeout=15) as response:
            if (source_url(response.geturl()) is None
                    or response.headers.get_content_type() != "text/html"):
                raise SourceError("Not a supported HTML page.")
            raw = response.read(2_500_001)
        if len(raw) > 2_500_000:
            raise SourceError("Page larger than permitted import size.")
        return raw.decode("utf-8-sig")
    except (HTTPError, URLError, OSError, TimeoutError, UnicodeError) as exc:
        raise SourceError("Website unavailable or response invalid.") from exc


class SourcePage(HTMLParser):
    """Collect links in page content and paragraphs from its article body."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.blocked = []
        self.body_depth = None
        self.explicit_body = False
        self.paragraph = None
        self.anchor = None
        self.paragraphs = []
        self.links = []
        self.stopped = False

    def handle_starttag(self, tag, attrs):
        if tag == "br" and self.paragraph is not None:
            self.paragraph.append("\n")
        if tag in VOID:
            return
        self.tags.append(tag)
        props = dict(attrs)
        classes = set((props.get("class") or "").split())
        if classes & EXCLUDED_CLASSES or (props.get("id") or "") in ("comments", "respond"):
            self.blocked.append(len(self.tags))
        if not self.explicit_body and tag in ("main", "article"):
            if tag == "article" or self.body_depth is None:
                self.body_depth = len(self.tags)
        if tag in ("div", "section", "article", "main") and classes & CONTENT_CLASSES:
            if not self.explicit_body:
                self.paragraphs = []
            self.explicit_body = True
            self.body_depth = len(self.tags)
        ignored = bool(self.blocked) or any(t in self.tags for t in EXCLUDED)
        within_page = "main" in self.tags or "article" in self.tags or self.body_depth is not None
        if tag == "a" and not ignored and self.anchor is None and (
                within_page or ("ol" in self.tags and "li" in self.tags)):
            self.anchor = (props.get("href") or "", [])
        if tag == "p" and not ignored and not self.stopped and self.body_depth is not None:
            self.paragraph = []

    def handle_data(self, data):
        if any(t in self.tags for t in ("script", "style", "noscript")):
            return
        if self.anchor is not None:
            self.anchor[1].append(data)
        if (self.paragraph is None or self.stopped or self.blocked
                or any(t in self.tags for t in EXCLUDED)):
            return
        if data.strip().casefold().startswith("the other stories"):
            self.stopped = True
            self.paragraph = None
            return
        self.paragraph.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.anchor is not None:
            href, text = self.anchor
            label = re.sub(r"\s+", " ", "".join(text)).strip()
            if href and 1 <= len(label) <= 260:
                self.links.append((href, label))
            self.anchor = None
        if tag == "p" and self.paragraph is not None:
            value = "".join(self.paragraph)
            value = re.sub(r"[ \t\r\f\v]+", " ", value)
            value = re.sub(r" *\n *", "\n", value).strip()
            if value:
                self.paragraphs.append(value)
            self.paragraph = None
        if tag in self.tags:
            pos = len(self.tags) - 1 - self.tags[::-1].index(tag)
            del self.tags[pos:]
        self.blocked = [depth for depth in self.blocked if len(self.tags) >= depth]
        if self.body_depth is not None and len(self.tags) < self.body_depth:
            self.body_depth = None


def parse_page(html):
    page = SourcePage()
    page.feed(html)
    page.raw_html = html
    if not page.paragraphs and not page.links:
        raise SourceError("No supported website text or chapter links found.")
    return page
