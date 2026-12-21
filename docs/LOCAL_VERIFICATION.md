# Vyasa Reader — Local run and verification (first Kannada story)

**Status (2026-12-20):** Instructions prepared, **not executed**. PR #5 was merged into `main`. This guide now targets `feature/reader-ui-redesign`, which now contains the screenshot-style reader layout source; actual desktop/mobile rendering has not been tested. Default in-app chapter selection needs no ZIP or mode switch. Optional HTTP Basic credentials are supported; the reviewed Aruni overlay remains private and uncommitted.

## 1. Clone the feature branch (Windows PowerShell)

From a terminal in the directory where you keep projects:

```powershell
git clone https://github.com/AshweejaKR/vyasa_reader.git
cd vyasa_reader
git switch --track origin/feature/reader-ui-redesign
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install "Flask>=3,<4"
```

Use Python 3.10+ (the code uses `Path.is_relative_to`). On Windows, **Gunicorn is not required** to run the Flask development app; it is for Linux deployment. The only app dependency needed for this local check is Flask.

Already have a clone? Ensure the checkout is clean **before** adding private data, fetch branch updates, and switch to `feature/reader-ui-redesign`; do not overwrite uncommitted work.

Linux/macOS alternative:

```sh
git clone https://github.com/AshweejaKR/vyasa_reader.git
cd vyasa_reader
git switch --track origin/feature/reader-ui-redesign
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Default in-app chapter reading

No extra setup or approved private ZIP required: open Stories or Parvas, then select a supported HTML story/chapter. The selected content is fetched into a private server cache once, then displayed in the reader. Use the **View original on VyasaOnline** link only when you choose. Password is optional: set **both** `VYASA_PRIVATE_USER` and `VYASA_PRIVATE_PASSWORD` if running a personal protected HTTPS server. See [`ON_DEMAND.md`](ON_DEMAND.md). The public catalog still marks the unreviewed original story `link_only` as metadata, not a UI restriction.

## 2. Baseline without private text

In the repository root, start the app:

```powershell
.\.venv\Scripts\python.exe app.py
```

Linux/macOS: `.venv/bin/python app.py`. Open these URLs on the same computer:

| URL | Expected |
| --- | --- |
| http://127.0.0.1:5000/ | Home, Stories, Parvas, Continue Reading |
| http://127.0.0.1:5000/health | `{"status":"ok"}` |
| http://127.0.0.1:5000/read/demo-story | Fictional demo and reading controls |
| http://127.0.0.1:5000/read/aruni-uddalaka | Attempts in-app Kannada story fetch and display; safe fallback with explicit original link if unavailable |
| http://127.0.0.1:5000/read/unknown | Not-found page (HTTP 404) |

This checkout deliberately excludes the separately reviewed translation, but can fetch a selected **unreviewed** HTML story into the private server cache; it does not change catalog approval.

## 3. Add the *private* approved story

1. Download the **Vyasa_Reader_Aruni_Approved_Private_Overlay.zip** provided separately in ChatGPT. Do not use the older `pending` draft ZIP. Extract it into a separate, private temporary folder first.
2. Confirm the extracted ZIP includes `INSTALL_PRIVATE.md`, `data/content/aruni-uddalaka.json`, and `data/catalog.json`. Read `INSTALL_PRIVATE.md`.
3. Copy its `data/content/aruni-uddalaka.json` into your checkout at `data/content/aruni-uddalaka.json`. This file is Git-ignored. It must contain six blocks (`p0001`–`p0006`) and `review_status: "approved"`.
4. **Only in your private local checkout**, edit the existing `data/catalog.json` entry with id `aruni-uddalaka`: set `"content_status": "approved"` and `"content_path": "aruni-uddalaka.json"`. Leave all other entries unchanged. Alternatively, use the ZIP's complete catalog snapshot **only if** your repository catalog still matches that snapshot.
5. Do **not** commit this private catalog edit or the translation file. The tracked `data/catalog.json` will appear modified in `git status`; this is intentional for private testing only.
6. Restart Flask if needed, and open http://127.0.0.1:5000/read/aruni-uddalaka .

Expected from the approved private overlay: six Kannada paragraphs, B.M. Ramesh / VyasaOnline credit, optional Original link, reader controls and bookmarks. Without the overlay, the app may show an **unreviewed** cached story instead. If the reviewed copy does not take priority, verify JSON path and both approval flags.

**Do not run the importer over this approved JSON**: `scripts/import_selected_story.py` refuses to overwrite existing content. The approved ZIP is already the selected reviewed text.

## 4. Priority check — local uploaded index and chapter format (not executed)

- Confirm the checked-in `data/reference/mahabharata_index.json` + CSV are present after pulling the feature branch. The snapshot contains exactly 18 Maha Parva entries, but only 223 chapter URLs for Adi Parva. Live website fallback is expected for Sabha and the other 16, and remains subject to fetch limits.
- On the first Adi Chapter 1 reader view, inspect Maha Parva → Upa Parva → Chapter breadcrumbs, a source-backed chapter position, top Previous/Next (Chapter 2 across the first Upa Parva boundary), and the pre-existing Android bottom navigation. Compare with the original author page; **do not mark Kannada shloka extraction complete from the heading alone**.
- When the index builder later creates `data/runtime/mah_index_v3/mahabharata_index.json`, restart Flask; that newer ignored file takes precedence without a Git commit. Review missing Adi Chapter 71 and 154 and any incomplete Parva before publishing an updated reference snapshot.

## 5. Previous main content checklist (not executed)

0. Open `/` in a fresh browser profile. **Main Mahabharata** should be selected, with the 18 source-linked Maha Parvas listed. Select **Individual Stories** using the collection setting, reload, verify it remains selected, then switch back and reload. If a saved explicit auto-resume preference redirects to a previous chapter, disable that preference on Home to inspect the library.

1. After pulling the latest feature branch and restarting Flask, open **Parvas** inside the app, not Stories. The separate Stories list is a selection of 59 narrative episodes.
2. Choose **Adi Parva**. If the website's current layout exposes **Anukramanika Parva**, select it, then **Chapter 1**. Older indexes such as Sabha Parva may list chapters directly: verify chapter links are grouped beneath real **Upa Parva** headings derived from their source titles.
3. Confirm Kannada text loads **inside** Vyasa Reader, the source is credited as B.M. Ramesh / VyasaOnline, and an unreviewed-preview notice appears. The optional Original link must not auto-open.
4. Check a second Maha Parva, such as **Sabha Parva**, and its first available chapter. Do not claim all 18 work from two successes.
5. On failure, record exact app route, source-page link, error/message and whether the site shows the requested chapter in Chrome. Index/chapter caches now use version `v2` paths under ignored `data/runtime/`; no need to delete private reviewed content.
6. Leave previously listed reader controls/Android PWA checks **TODO for later**; the main acceptance goal here is accurate actual Mahabharata text by Parva/Upa Parva/chapter.

## 5. Responsive reader UI manual acceptance (deferred TODO; not executed)

The design is implemented as source only; do not mark these checks passed until tested on real desktop/Android devices.

1. On Windows, open `http://127.0.0.1:5000/read/demo-story` in a desktop browser at **1440px or wider**. Expect a left library/available-Parva sidebar, central Kannada story, right real-time reading progress panel, and A−/A+/moon/bookmark toolbar. The demo is **fictional**. The Parva sidebar lists source-derived titles only **after the Parva index has been opened and cached**.
2. Scroll through demo paragraphs. The right-side percent should update from **visible content position**, eventually reaching 100% near the final block. This is a **scroll-position approximation**, not proof that the chapter was read. Refresh and confirm the existing paragraph bookmark/resume restores approximately the same location.
3. Switch to ~**360px and 412px** widths in browser dev tools. Expect compact title/controls at top, a single narrow Kannada text column, and **fixed Previous / Home / Chapters / Next** buttons at bottom. Disabled buttons must not be clickable. Scroll all the way to the last paragraph: no horizontal overflow or text hidden behind the bottom bar or Android navigation safe area.
4. Click A−/A+, moon, and bookmark. They must remain keyboard/touch-accessible; font size/theme persist across refresh, bookmark remains in Home's Bookmarks list, and its restored anchor works. Confirm the icon-only controls have accessible labels and bookmark success feedback.
5. Click the mobile **Chapters** button. For source Parva chapters it should return to the current Parva chapter list; for stories to the Stories list. The optional **View original on VyasaOnline** link should be the **only** action that takes the user away from the app. The Original link is not a precondition for reading a supported chapter.
6. On actual Android Chrome use a trusted HTTPS app URL (not your Windows PC's `127.0.0.1`). Install via Chrome, open the home-screen icon, verify fixed navigation/spacing and that auto-resume still works. PWA shell-only offline behavior is unchanged. **No real phone or EC2 test has been run**.

## 6. Manual acceptance checks

| Check | Action | Expected |
| --- | --- | --- |
| Kannada layout | Open Aruni at ~360 px and desktop width; use A+ until the story scrolls | Six readable paragraphs; no horizontal scrolling |
| Content/source | Compare first and last paragraphs with VyasaOnline; click Original | Correct text and source URL; no comments, menu, or "The other stories" |
| Theme and font | Use A+/A− and Dark/Light, refresh | Settings persist in this browser |
| Bookmark | Scroll, click Bookmark this spot; return Home | Bookmark appears; selecting it returns near saved paragraph |
| Resume | Scroll on Aruni, navigate away, then open `http://127.0.0.1:5000/?launch=pwa` | Should auto-resume Aruni near saved spot (simulates app-icon launch) |
| Manual navigation | From Stories choose Demo or Aruni directly | Explicit choice is not overridden by resume |
| Auto-resume off | Uncheck Auto-resume on Home; revisit `/?launch=pwa` | Home stays visible; Continue Reading still available |
| Fallback: review | Temporarily set private JSON `review_status` to `pending`; refresh | Private pending text never displayed as approved. An independently fetched unreviewed preview may appear with a warning. Restore to `approved` after test |
| Fallback: missing file | Temporarily move private story JSON elsewhere; refresh | App safely falls back to a separate unreviewed website preview if available. Restore reviewed file |
| Browse | Open Stories Index or Parvas Index | Lists chapters inside the app; external navigation only when Original link clicked |
| Service worker | Visit `/sw.js`, DevTools > Application > Service Workers | Registration can be inspected on localhost; **story pages are not offline-cached** |

**Limits:** PWA installation on an actual Android phone and the EC2 deployment require HTTPS and remain **separate, unverified** tests. Reading state uses browser `localStorage` only. A fresh browser profile or cleared site data loses it. A phone cannot visit your PC's `127.0.0.1` address. Selected compatible HTML stories/chapters now use private server caching by default; not all chapter/PDF layouts are supported.

## 7. Leave the feature branch clean

After testing, store the private overlay ZIP separately. If `data/catalog.json` was changed **only** for this private trial, restore the public catalog:

```powershell
git status --short
git restore data/catalog.json
git status --short
```

**Warning:** `git restore data/catalog.json` discards *all* local changes to that tracked file. Never use it if you have other catalog edits you want to keep. The ignored private story JSON may remain on disk; verify it is not added to Git. Do not use `git add -f` to force-add the private JSON, and do not commit a public catalog `approved` entry without a matching permitted content deployment.

## 8. Record outcomes

For each acceptance check, record **Pass/Fail**, browser/OS, any failure steps and screenshot locally. Do not mark Android/EC2 as verified until tested on those devices. PR #5 is merged already; the **new UI redesign branch** is separate and unmerged. A documentation-only sync does not complete the redesign.
