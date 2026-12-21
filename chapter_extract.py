"""Extract verse/translation text from old articles or newer chapter cards."""
import json
import re
from html.parser import HTMLParser

VERSE = re.compile(r"^\s*(?:\d{8}[a-z]?|(?:ಶ್ಲೋಕ|shloka|sloka)\s*[0-9೦-೯]+)", re.I)
CARDS = {"verse-card", "shloka-card", "sloka-card", "shloka",
         "verse-text", "shloka-text", "translation-text", "verse-block",
         "meaning-text", "kannada-translation", "verse-translation"}
COLLECTIONS = ("sections", "groups", "verses", "shlokas", "items", "stanzas")


def _clean(text):
    return re.sub(r"[ \t\r\f\v]+", " ", re.sub(r" *\n *", "\n", text)).strip()


class ChapterMarkup(HTMLParser):
    """Capture meaningful chapter cards and JSON data, not the site's menus."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.card = None
        self.script = None
        self.blocks = []
        self.data = []

    def handle_starttag(self, tag, attrs):
        if tag == "br" and self.card:
            self.card[2].append("\n")
        if tag in ("br", "img", "input", "meta", "link", "hr"):
            return
        self.tags.append(tag)
        attrs = dict(attrs)
        classes = set((attrs.get("class") or "").lower().split())
        if tag == "script" and attrs.get("type", "").lower() in (
                "", "text/javascript", "application/javascript", "application/json"):
            self.script = []
        if (self.card is None and tag in ("div", "section", "p")
                and (classes & CARDS or attrs.get("data-verse-number"))):
            self.card = (len(self.tags), "verse" if
                         (classes & {"verse-text", "shloka-text", "shloka", "verse-block",
                                     "verse-card", "shloka-card", "sloka-card"})
                         else "paragraph", [])

    def handle_data(self, text):
        if self.script is not None:
            self.script.append(text)
        if self.card is not None and not any(
                tag in self.tags for tag in ("script", "style", "nav")):
            self.card[2].append(text)

    def handle_endtag(self, tag):
        if tag == "script" and self.script is not None:
            self.data.append("".join(self.script))
            self.script = None
        if self.card is not None and len(self.tags) == self.card[0]:
            value = _clean("".join(self.card[2]))
            if value:
                self.blocks.append((self.card[1], value))
            self.card = None
        if tag in self.tags:
            index = len(self.tags) - 1 - self.tags[::-1].index(tag)
            del self.tags[index:]


def _json_blocks(obj, limit=1200):
    blocks = []

    def walk(node, depth=0):
        if depth > 12 or len(blocks) >= limit:
            return
        if isinstance(node, list):
            for member in node:
                walk(member, depth + 1)
            return
        if not isinstance(node, dict):
            return
        lower = {str(k).lower().replace("_", ""): v for k, v in node.items()}
        verse = next((lower[k] for k in
                      ("shloka", "sloka", "verse", "sanskrit", "original", "sanskrittext")
                      if isinstance(lower.get(k), str) and lower[k].strip()), None)
        meaning = next((lower[k] for k in
                        ("translation", "kannada", "meaning", "kannadatranslation",
                         "translationtext", "kannadatext")
                        if isinstance(lower.get(k), str) and lower[k].strip()), None)
        if verse and meaning:
            number = lower.get("number", lower.get("id", ""))
            label = (f"ಶ್ಲೋಕ {number}\n" if isinstance(number, (int, str))
                     and str(number).strip().isdecimal() else "")
            blocks.append(("verse", label + _clean(verse)))
            blocks.append(("paragraph", _clean(meaning)))
            return
        for key in COLLECTIONS:
            child = lower.get(key)
            if isinstance(child, list):
                if isinstance(lower.get("title"), str):
                    blocks.append(("heading", _clean(lower["title"])))
                walk(child, depth + 1)
        for key in ("data", "chapter", "reader", "content"):
            if isinstance(lower.get(key), (dict, list)):
                walk(lower[key], depth + 1)

    walk(obj)
    return blocks


def _embedded(markup):
    results = []
    decoder = json.JSONDecoder()
    for raw in markup.data:
        if len(raw) > 2_000_000 or not any(
                key in raw.lower() for key in ("shloka", "verse", "translation")):
            continue
        try:
            results.extend(_json_blocks(json.loads(raw)))
            continue
        except (ValueError, TypeError):
            pass
        # Some WordPress themes hydrate their reader with a JSON JS assignment.
        for match in list(re.finditer(
                r"(?:shloka|verse|chapter|reader)[a-z_]*\s*=\s*(?=[{\[])",
                raw, re.I))[:12]:
            start = raw.find("=", match.start()) + 1
            try:
                obj, _ = decoder.raw_decode(raw[start:].lstrip())
            except ValueError:
                continue
            results.extend(_json_blocks(obj))
    return results


def _evidence(blocks):
    verse_count = sum(kind == "verse" or bool(VERSE.match(text))
                      for kind, text in blocks)
    kannada_count = sum(sum("\u0c80" <= ch <= "\u0cff" for ch in text)
                        for _, text in blocks)
    return verse_count, kannada_count


def extract(html, paragraphs):
    """Return ordered, typed blocks or nothing; never treat the page header as text."""
    markup = ChapterMarkup()
    markup.feed(html)
    old = [("verse" if VERSE.match(text) else "paragraph", _clean(text))
           for text in paragraphs if isinstance(text, str) and text.strip()]
    candidates = [old, markup.blocks, _embedded(markup)]
    best = max(candidates, key=lambda b: (_evidence(b)[0], _evidence(b)[1]))
    verse_count, kannada_count = _evidence(best)
    if verse_count < 1 or kannada_count < 80:
        return []
    first = next(i for i, (kind, text) in enumerate(best)
                 if kind == "verse" or VERSE.match(text))
    # Keep one source summary (if present); omit site chrome before actual verses.
    summary = [block for block in best[:first]
               if len(block[1]) >= 60 and "\u0c80" <= block[1][0] <= "\u0cff"]
    selected = summary[-1:] + best[first:]
    return [{"id": f"p{i:04d}", "type": kind, "text": text}
            for i, (kind, text) in enumerate(selected[:1200], 1)]
