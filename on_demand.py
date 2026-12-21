"""Click-to-read VyasaOnline Parva/Upa-Parva/chapter indexes and private cache."""
import hashlib
import json
import os
import re
import threading
import time
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit

from source_html import SourceError, fetch_html, parse_page, source_url
from index_catalog import menu as saved_menu, records as saved_records
from chapter_extract import extract

ROOT = Path(__file__).resolve().parent / "data" / "runtime"
INDEX = {
    "stories": "https://www.vyasaonline.com/stories-in-mahabharata-kannada/",
    "parvas": "https://www.vyasaonline.com/translations10/",
}
LOCK = threading.Lock()
PARVA_PATH = re.compile(r"^/[a-z-]+-parva/$")
CHAPTER_PATH = re.compile(r"^/[a-z-]+-chapter-\d+/$")
POST_PATH = re.compile(r"^/\d{4}/\d{2}/\d{2}/[^/]+/mahabharata/$")


def _id(url):
    return "v-" + hashlib.sha256(url.encode("utf-8")).hexdigest()[:20]


def _read(path, fallback):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return fallback


def _write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, suffix=".tmp",
                            delete=False) as output:
        json.dump(value, output, ensure_ascii=False, indent=2)
        output.write("\n")
        temp_name = output.name
    os.replace(temp_name, path)


def _page(url):
    """Permit at most 20 uncached fetches/hour with one Flask worker."""
    with LOCK:
        history = ROOT / "fetch_times.json"
        now = time.time()
        recent = [t for t in _read(history, []) if isinstance(t, (int, float))
                  and now - 3600 < t <= now]
        if len(recent) >= 20:
            raise SourceError("Hourly fetch limit reached; try cached pages later.")
        _write(history, recent + [now])
    return parse_page(fetch_html(url))


def registry():
    entries = _read(ROOT / "registry.json", {})
    combined = entries if isinstance(entries, dict) else {}
    combined.update(saved_records())
    return combined


def _link_kind(section, parent, url, title):
    path = urlsplit(url).path
    if section == "stories":
        return "chapter" if POST_PATH.fullmatch(path) else None
    if parent is None:
        return "parva" if PARVA_PATH.fullmatch(path) else None
    root = urlsplit(parent["url"]).path
    if parent["kind"] == "parva" and path.startswith(root):
        suffix = path[len(root):]
        if re.fullmatch(r"[a-z-]+-parva(?:-\d+)?/", suffix):
            return "upa_parva"
    if CHAPTER_PATH.fullmatch(path):
        return "chapter"
    if POST_PATH.fullmatch(path) and any(word in title.casefold()
            for word in ("ಪರ್ವ", "ಅಧ್ಯಾಯ", "chapter")):
        return "chapter"
    if parent["kind"] == "upa_parva" and path.startswith(root):
        if re.fullmatch(r"chapter-\d+/", path[len(root):]):
            return "chapter"
    return None


def navigation(section, parent=None):
    if section not in INDEX:
        return None
    records = registry()
    node = records.get(parent) if parent else None
    if parent and (section != "parvas" or not isinstance(node, dict)
                   or node.get("kind") not in ("parva", "upa_parva")):
        return None
    if section == "parvas":
        known = saved_menu(parent)
        if known is not None:
            return known
    url = node["url"] if node else INDEX[section]
    # New index version excludes cached mixed Story/Parva/footer links.
    version = "index-v3-" if section == "parvas" and parent is None else "index-v2-"
    cache_path = ROOT / (version + _id(url) + ".json")
    cached = _read(cache_path, None)
    if isinstance(cached, list) and cached:
        return cached
    page = _page(url)
    found, seen = [], set()
    for href, title in page.links:
        address = source_url(href, url)
        if not address or address == url or address in seen:
            continue
        kind = _link_kind(section, node, address, title)
        if kind is None:
            continue
        seen.add(address)
        found.append({"id": _id(address), "title": title, "url": address, "kind": kind})
    if node and node["kind"] == "parva" and any(e["kind"] == "upa_parva" for e in found):
        found = [entry for entry in found if entry["kind"] == "upa_parva"]
    if not 1 <= len(found) <= 500:
        raise SourceError("No supported Parva/chapter links found; use the original index.")
    for entry in found:
        records[entry["id"]] = {
            **entry, "collection": section, "parent": parent or section,
        }
    _write(ROOT / "registry.json", records)
    _write(cache_path, found)
    return found


def item(item_id):
    if not isinstance(item_id, str) or not item_id.startswith("v-") or len(item_id) != 22:
        return None
    record = registry().get(item_id)
    return record if isinstance(record, dict) and record.get("kind") == "chapter" else None


def register_direct(entry):
    address = source_url(entry["source_url"])
    if not address:
        return None
    item_id = _id(address)
    records = registry()
    if item_id not in records:
        records[item_id] = {
            "id": item_id, "title": entry["title"], "url": address,
            "kind": "chapter", "collection": entry["collection"],
            "parent": entry["collection"],
        }
        _write(ROOT / "registry.json", records)
    return item_id


def reader_item(record):
    return {
        "id": record["id"], "title": record["title"],
        "collection": record["collection"], "source_url": record["url"],
        "source_name": "VyasaOnline", "author": "B.M. Ramesh",
        "content_status": "preview",
    }


def load_chapter(record):
    path = ROOT / "chapters-v2" / (record["id"] + ".json")
    existing = _read(path, None)
    if isinstance(existing, dict) and existing.get("auto_preview") is True:
        return existing
    page = _page(record["url"])
    blocks = extract(page.raw_html, page.paragraphs)
    plain = "\n\n".join(block["text"] for block in blocks)
    if (not blocks or len(plain) > 450_000
            or sum("\u0c80" <= ch <= "\u0cff" for ch in plain) < 80):
        raise SourceError(
            "Chapter headings found but verses/translation were not available "
            "in the fetched HTML. The original may load content with JavaScript."
        )
    content = {
        "title": record["title"], "author": "B.M. Ramesh",
        "source_name": "VyasaOnline", "source_url": record["url"],
        "imported_at": datetime.now(timezone.utc).isoformat(),
        "source_sha256": hashlib.sha256(plain.encode("utf-8")).hexdigest(),
        "review_status": "auto_unreviewed", "auto_preview": True,
        "blocks": blocks,
    }
    _write(path, content)
    return content


def cached_titles():
    titles = {}
    for record in registry().values():
        if isinstance(record, dict) and record.get("kind") == "chapter":
            folder = ROOT / "chapters-v2" / (record["id"] + ".json")
            if folder.is_file():
                titles[record["id"]] = record["title"]
    return titles


def neighbors(record):
    all_records = registry()
    chapter_no = record.get("chapter_number")
    if record.get("parva_id") and isinstance(chapter_no, int):
        in_book = {e.get("chapter_number"): e for e in all_records.values()
                   if isinstance(e, dict) and e.get("kind") == "chapter"
                   and e.get("parva_id") == record["parva_id"]
                   and isinstance(e.get("chapter_number"), int)}
        before = in_book.get(chapter_no - 1)
        after = in_book.get(chapter_no + 1)
        return (reader_item(before) if before else None,
                reader_item(after) if after else None)
    siblings = [e for e in all_records.values()
                if isinstance(e, dict) and e.get("kind") == "chapter"
                and e.get("parent") == record["parent"]]
    ids = [e["id"] for e in siblings]
    if record["id"] not in ids:
        return None, None
    i = ids.index(record["id"])
    return (reader_item(siblings[i - 1]) if i else None,
            reader_item(siblings[i + 1]) if i + 1 < len(siblings) else None)
