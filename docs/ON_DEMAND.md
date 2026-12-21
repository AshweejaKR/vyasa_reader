# Default in-app Kannada chapter reading

**Status (2026-12-20):** Default story reading merged into `main` in PR #5. The redesign branch has visually observed Android UI and new source-only Parva/Upa Parva/chapter parsing. **Live chapter extraction is not verified**; permission is for personal, non-commercial use, not public redistribution.

## Reader flow — no mode switch

1. Open the app home page at `http://127.0.0.1:5000/`. **Main Mahabharata (18 Maha Parvas)** is the default collection. Its root index now comes from the checked-in JSON snapshot (or the newer ignored local runtime JSON), not a website request. The user can select Individual Stories and persist that preference separately. New profiles have auto-resume off.
2. Select Maha Parva → Upa Parva → Chapter from the checked-in JSON where indexed. Incomplete or missing indexes fall back to fetching only the chosen index page from VyasaOnline within the existing per-hour quota. The current bundled JSON contains 223/1,995 chapter URLs (Adi Parva only); missing Adi chapters 71/154 and the remaining 17 Parvas need review. The Stories mode stays separate, Harivamsha stays outside the 18, and there is no background bulk download.
3. Select one story or chapter. Flask retrieves **that one allowed VyasaOnline HTML page** (unless cached). Chapter extraction first checks the source's older numbered-verse paragraphs, newer verse-card markup, and embedded JSON/JSON-literal reader data; it preserves order and types as verse/heading/paragraph. Text must contain recognized verse evidence and sufficient Kannada characters before entering the private unreviewed cache. Pages that require an external JavaScript request to render verses may still fail with an explicit diagnostic, never with invented content.
4. A successfully fetched chapter is stored privately in `data/runtime/chapters-v2/v-*.json`. App index priority: `data/runtime/mah_index_v3/mahabharata_index.json` if present/valid → `data/reference/mahabharata_index.json` → bounded live fetch for pending menus, with existing `data/runtime/index-v2-*.json` live-index cache. The CSV is for manual checks only, not consumed by Flask. Chapter-body retrieval remains independent and may fail on changed WordPress HTML.
5. Use **View original on VyasaOnline** in the reader **only when you intentionally want to visit the source**. The source-list page also has an explicit original-index link. Fetch failures, PDF-only sources and unsupported layouts show an in-app notice, never an automatic offsite redirect.
6. Reader controls, bookmarks and auto-resume work for displayed chapters. Browser `localStorage` stores reading progress; the server, not the phone, stores text. Service worker still caches **app shell only**: chapter reading while fully offline is not implemented.

Each fetched chapter is marked `auto_unreviewed` and visibly identified as an unreviewed preview. The catalog is never silently marked `approved`; a separately reviewed private JSON still takes priority. Source layouts can change, so not every chapter is guaranteed to parse correctly.

## Run locally — Windows PowerShell

From a clean checkout of the feature branch, using Python 3.10+:

```powershell
git switch feature/reader-ui-redesign
git pull --ff-only origin feature/reader-ui-redesign
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install "Flask>=3,<4"
.\.venv\Scripts\python.exe app.py
```

No `VYASA_ON_DEMAND` flag, password or private content ZIP is required for default local browsing. Open `http://127.0.0.1:5000/`. The Flask development server binds to `127.0.0.1`: it is for local testing, not production.

### Optional private HTTP Basic password

By default, the app does **not** prompt for a password. To protect your own HTTPS server, set **both** environment variables before starting:

```powershell
$env:VYASA_PRIVATE_USER = "reader"
$env:VYASA_PRIVATE_PASSWORD = "SET_YOUR_OWN_LONG_SECRET"
.\.venv\Scripts\python.exe app.py
```

If both are unset, no login prompt. If only one is configured, access fails closed (503). When enabled, use HTTPS before remote access; Basic credentials are not encrypted on plain HTTP. Do not put passwords into Git. To remove the local password prompt, unset the variables in the same terminal session and restart the app. Do not expose an anonymous translated-text service publicly: the known author permission was for the described **personal**, non-commercial app; obtain broader permission and implement appropriate access/abuse controls before public publishing.

## Verification checklist — not executed

| Test | Action | Expected |
| --- | --- | --- |
| Home | Open `/` without any VYASA env variables | Home works; no password prompt |
| Stories | Click Stories or Browse Kannada stories | Story list appears within Vyasa Reader |
| Parvas | Click Parvas → Adi Parva → linked Upa Parva (if present) → Chapter 1 | In-app Kannada chapter text; no website redirect; unsupported sources show notice |
| Story | Click Aruni Uddalaka or Upamanyu | Kannada text in app if source HTML is compatible |
| Original | Click View original on VyasaOnline | Original website opens only by this action |
| Cache | Reopen the same story | Text loaded from `data/runtime/`, no new request |
| Controls | Adjust font/theme, bookmark paragraph, reopen | Browser preferences/bookmark/resume work |
| Unreviewed | Open auto-fetched story | Source attribution and unreviewed notice visible |
| Unsupported | Open a PDF-only or malformed page | Safe in-app unavailable message and original link |
| Fetch quota | Exceed 20 first-time source fetches/hour | Further first-time fetches blocked; cached pages still open |
| Optional password | Set both private credential variables | Browser Basic login prompt and HTTPS needed remotely |

If a source index fails, inspect the original-index link, update local feature branch, and retry. Earlier failed zero-link indexes were not cached. Do not delete the entire `data/runtime/` folder or reviewed `data/content/` files casually: bookmarked paragraph anchors can change if chapters are re-fetched.

## Limits and safeguards

- HTTPS allowlist: `vyasaonline.com` and `www.vyasaonline.com`; redirects and URL extensions for PDFs/archives/images blocked. Plain text is escaped in Jinja; no remote HTML/script execution.
- Only one selected index or chapter page is fetched at a time. No background bulk crawler, automatic per-chapter refresh, or all-chapter pre-download.
- The current code aims for **20 uncached outbound requests/hour**, counts index fetches and stores timestamps in `data/runtime/fetch_times.json`. **Deployment mismatch:** `deploy/vyasa-reader.service` currently starts **two Gunicorn workers**, but its lock is process-local and the JSON file update is not atomic between workers. This quota cannot be relied upon with the checked-in deployment config. Before remote deployment, use one worker or implement a shared atomic rate limiter; this documentation update does **not** change the service file.
- Cached translations and index metadata are Git-ignored under `data/runtime/`; do not force-commit them or the separately approved private Aruni overlay.
- A story whose source HTML cannot be parsed is *not* promised to work; original website remains available on explicit request. 2026-12-21 dual chapter parser was source-inspected only; original Chapter 2's interactive cards may require a site-specific JS data loader. Do not claim all 243 verses are imported without live comparison.
- Reader UI remains on this feature branch; a **separate source-only chapter-navigation update** now recognizes main Parvas, linked Upa Parvas and chapter URLs, broadens HTML index-link capture, and uses versioned private caches. It does **not** import bulk source text or auto-approve translations. Actual full-chapter parsing, all 18 Parvas, Android PWA, and EC2 security have **not been tested**.
