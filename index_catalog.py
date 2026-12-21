"""Read a reviewed-source index snapshot without fetching or publishing chapter text."""
import hashlib
import json
from pathlib import Path

from source_html import source_url

BASE = Path(__file__).resolve().parent / "data"
SOURCES = (
    BASE / "runtime" / "mah_index_v3" / "mahabharata_index.json",
    BASE / "reference" / "mahabharata_index.json",
)


def _id(value):
    return "v-" + hashlib.sha256(value.encode("utf-8")).hexdigest()[:20]


def _url(value):
    return isinstance(value, str) and value.startswith("https://") and source_url(value) == value


def _source():
    for path in SOURCES:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if (isinstance(data, dict) and data.get("schema_version") == 3
                and isinstance(data.get("parvas"), list)
                and len(data["parvas"]) == 18):
            return data
    return None


def catalog():
    """Return (records, menus). Unknown/incomplete pages still use live fallback."""
    data = _source()
    if not data:
        return {}, {}
    records, menus, root = {}, {}, []
    for parva in data["parvas"]:
        url = parva.get("url")
        if not _url(url) or not isinstance(parva.get("title"), str):
            continue
        pid = _id(url)
        book = {
            "id": pid, "url": url, "title": parva["title"],
            "kind": "parva", "collection": "parvas", "parent": "parvas",
            "parva_number": parva.get("number"),
            "chapter_total": parva.get("expected_chapters"),
        }
        records[pid] = book
        root.append(book.copy())
        upas = []
        for position, upa in enumerate(parva.get("upa_parvas", []), 1):
            uurl = upa.get("url")
            if not _url(uurl) or not isinstance(upa.get("title"), str):
                continue
            uid = _id(uurl) if uurl != url else _id(url + "#upa-" + str(position))
            section = {
                "id": uid, "url": uurl, "title": upa["title"],
                "kind": "upa_parva", "collection": "parvas", "parent": pid,
                "parva_id": pid, "upa_number": position,
            }
            records[uid] = section
            upas.append(section.copy())
            chapters = []
            for chapter in upa.get("chapters", []):
                curl = chapter.get("url")
                if not _url(curl) or not isinstance(chapter.get("title"), str):
                    continue
                cid = _id(curl)
                leaf = {
                    "id": cid, "url": curl, "title": chapter["title"],
                    "kind": "chapter", "collection": "parvas", "parent": uid,
                    "parva_id": pid, "chapter_number": chapter.get("number"),
                    "chapter_total": parva.get("expected_chapters"),
                }
                records[cid] = leaf
                chapters.append(leaf.copy())
            if upa.get("indexed") and chapters:
                menus[uid] = chapters
        if parva.get("indexed") and upas:
            menus[pid] = upas
    if len(root) == 18:
        menus[None] = root
    return records, menus


def records():
    return catalog()[0]


def menu(parent=None):
    return catalog()[1].get(parent)
