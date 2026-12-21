# Vyasa Reader

**Status (2026-12-21):** `main` contains the merged default click-to-read source (PR #5); `feature/reader-ui-redesign` adds the mobile/desktop redesign and a **bundled incomplete 18-Parva navigation snapshot**. The user visually checked the earlier Android reader layout; the updated chapter-format layout, all indexes and actual shloka text extraction remain **not verified in a running app**. Approved Aruni text remains private; do not commit translations.

Small, independent Kannada Mahabharata reader for **Android and PC**, intended to run on an AWS EC2 instance. Goal: comfortable reading and resume from where you stopped.

## Experience

- Open the app to the full Mahabharata library by default; automatic last-chapter resume is **off for new browser state** and can be switched on explicitly. Existing users who enabled auto-resume keep their choice.
- Browse Stories or Parvas/Chapters. The redesigned **desktop** reader has a left library/chapter sidebar, central Kannada text, and right progress panel. **Mobile** has a compact header, A−/A+ controls, theme/bookmark icons, and fixed Previous/Home/Chapters/Next navigation. The progress percentage is an **approximation from current scroll position**, not a record of reading comprehension.
- **Default library:** Home opens with the **Main Mahabharata — 18 Maha Parvas** list selected, fetched from the website's index once and privately cached. Choose one Maha Parva → linked Upa Parva → chapter; on older pages, source-derived Upa Parva names appear as headings above chapter links. Use the **Home → ಮೊದಲು ತೋರಿಸಬೇಕಾದ ವಿಭಾಗ** selector to switch to **Individual Stories**; the choice is stored only in this browser (`vyasa.v1.libraryMode`). The separately linked Stories index is a collection of selected episodes, not the full epic. Harivamsha is not counted among the 18 main Parvas. A selected HTML chapter is fetched into private server cache and marked unreviewed; Original is always optional.
- Same-browser/device progress only; clearing site data or using private browsing can remove it. **Exact resume does not work reliably inside external VyasaOnline pages.**

## Chapter text extraction (two WordPress formats)

- `chapter_extract.py` distinguishes the older **numbered shloka + Kannada explanation paragraphs** format from newer **verse-card / embedded chapter JSON** content. It retains source order and labels verses without rewriting the original text. A chapter is cached only when verse evidence and Kannada text pass validation.
- Live WordPress pages whose verses are **injected by JavaScript from an external endpoint** may still be unavailable to this server-side HTML parser; the app displays a clear error and keeps the optional Original link. This source change has **not been run against Chapter 2 or Chapter 123** in local Flask/Android. Do not declare complete text verified without comparing a full chapter, its ending and shloka numbers to the original.
- Navigation metadata JSON/CSV is independent from chapter content parsing; no catalog rebuild required.

## Checked-in Parva index (metadata only)

- `data/reference/mahabharata_index.json` and `data/reference/mahabharata_index.csv` are the user's **2026-12-21 snapshot**. The JSON drives Parva → Upa Parva → Chapter menus; the CSV is for manual review and **is not parsed at runtime**. Neither file contains chapter text.
- **Incomplete snapshot:** 18 Maha Parva records; 223 of 1,995 expected chapter URLs; only Adi Parva is indexed, with 223 of 225 links and missing chapter numbers **71, 154**. Sabha Parva plus the other 16 remain pending. Do not treat counts or the English/Kannada source labels as proof of chapter completeness.
- At runtime the server first checks the newer ignored `data/runtime/mah_index_v3/mahabharata_index.json` (if generated), otherwise the committed reference JSON. Known menus load locally without a source request; **unfinished Parvas and Upa Parvas fall back to single-page VyasaOnline index fetches**. Existing private chapter-text fetching stays on demand and may still fail on newer site HTML.
- Chapter screens now show source-backed Maha Parva / Upa Parva / Chapter breadcrumbs, chapter number within its Maha Parva when known, and top Previous/Next links, while retaining existing mobile controls and explicit Original link. No unsupported shloka counts are generated.
- Before marking the catalog complete, regenerate and manually review missing/duplicate chapters; replace the reference files with a verified snapshot. The developer-authored translator text is never committed by this feature.

## Design choices

- **Python Flask + HTML/CSS/JavaScript**; no React, database, accounts, or complex architecture.
- JSON catalog; selected website translations may be imported individually under the documented personal-app permission, with BM Ramesh / VyasaOnline attribution and original links.
- Browser `localStorage` for saved position, bookmarks, and display settings.
- HTTPS Progressive Web App (PWA); Nginx + Gunicorn + systemd on Amazon Linux EC2.
- No automated bulk scraping or unauthorized copying of translations.

## Run locally (not run / not verified)

```
python -m venv .venv
.venv\Scripts\activate          # Windows; on Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Smoke check, with the app running on http://127.0.0.1:5000:

1. `/` shows "Vyasa Reader", Stories and Parvas navigation, an empty Continue Reading state, and Kannada titles.
2. `/stories` and `/parvas` lead to the app's VyasaOnline-based story and Maha Parva indexes; no special mode switch.
3. The demo story opens at `/read/demo-story` with its demo notice, credit, and Next link. It is fictional text written for testing.
4. `/read/aruni-uddalaka` tries to fetch the selected Kannada story into a private server cache and render it in app; if extraction fails, it displays an unavailable notice and an optional source link.
5. `/health` returns `{"status":"ok"}`.
6. `/anything-else` and `/read/unknown` show the "Page not found" page with a 404 status.

## Reader manual checks (redesigned UI; not run / not verified)

Open `/read/demo-story` at about 360 px, 412 px, and desktop width (browser dev tools device mode, plus a real Android phone if available):

1. Text is legible; the column is narrow with generous line and paragraph spacing; no horizontal scrolling.
2. A- and A+ change text size and disable at the limits; Dark/Light mode switches the theme.
3. Refresh the page: size and theme are kept (`vyasa.v1.fontStep`, `vyasa.v1.theme` in localStorage).
4. Tab through Back to library, A-, A+, theme toggle, and Previous/Next; focus is visible.
5. The demo verse keeps its line break. A supported story (`/read/aruni-uddalaka`) should display Kannada paragraphs within the reader; the original link is optional.

## Resume and bookmarks manual checks (Phase 04; not run / not verified)

State is one versioned localStorage key, `vyasa.v1.state` (last item, block anchor, offset ratio, time, per-item positions, bookmarks, auto-resume flag). A "fresh launch" is a new browser session (no `vyasa.v1.session` in sessionStorage) that did not come from another page of this site, or an installed-app icon launch marked by `/?launch=pwa`. The app removes this marker before normal navigation; ordinary Home links and refreshes must not trigger app-icon auto-resume.

1. Open `/read/demo-story`, scroll mid-way, close the tab/browser, open `/` again: it redirects to the demo near the same paragraph.
2. Refresh, A-/A+, theme change: the nearest paragraph stays in view.
3. Click the site title or Stories/Parvas, then Home: no redirect. Previous/Next and explicit links always open the chosen item.
4. Turn Auto-resume off on Home: a fresh launch shows the Continue Reading button instead.
5. Bookmark this spot, then open it from the Home bookmark list; Remove deletes it.
6. Set `vyasa.v1.state` to `{bad` or `[]`, or to a deleted item id: pages load normally with no redirect.
7. Unsupported source pages show an unavailable notice; source-site reading position is not saved. Successfully displayed HTML chapters can be bookmarked.

Limits: positions and bookmarks live only in this browser on this device. Clearing site data, private/incognito mode, or another phone/browser loses them.

## Content rules (Phase 02)

- `content_status` is `link_only` or `approved`. `approved` items load a JSON file from `data/content/` (blocks of `heading`, `paragraph`, `verse`, each with a stable `id`).
- Only the fictional demo is currently `approved` **in the public catalog**. A six-paragraph `aruni-uddalaka` translation has been source-reviewed and placed in an **approved, private overlay** with a matching private catalog. The overlay is not deployed; the public catalog remains `link_only`. The one-story importer remains available for later manual re-import, which starts at `review_status: pending`. Flask refuses to render imported text without `review_status: "approved"`; see `docs/FIRST_IMPORT.md`.

## Local verification (not run)

Use [`docs/LOCAL_VERIFICATION.md`](docs/LOCAL_VERIFICATION.md) and [`docs/ON_DEMAND.md`](docs/ON_DEMAND.md) for Windows setup and default in-app chapter browsing. No `VYASA_ON_DEMAND` switch or mandatory login is needed locally. A reader may set both `VYASA_PRIVATE_USER` and `VYASA_PRIVATE_PASSWORD` to protect a private HTTPS deployment. The selected story text is cached under Git-ignored `data/runtime/` and is **not** marked editorially approved. The public catalog remains `link_only` for unreviewed source material. Runtime behavior, Android and EC2 have not been verified.

## Library mode: default Main Mahabharata, optional Individual Stories

The Home selector defaults to `parvas`. Switching to `stories` changes the visible Home collection and stores `vyasa.v1.libraryMode` in localStorage; direct links to either library remain available. The initial Home view fetches **only the 18-Maha-Parva index** when not cached, not all chapters. Older Parva pages that list chapter links directly can show Upa Parva headings from prefixes in the **source's own Kannada chapter titles**. Newly created `vyasa.v1.state` uses `auto=false` unless the user enables automatic resume; this does not erase saved reading positions. Existing explicit auto-resume preference remains supported.

## Main content-reading priority and deferred checks

The latest feature-branch source targets actual VyasaOnline **Maha Parva → Upa Parva (if linked) → Chapter** navigation. The first manual acceptance target is Adi Parva → Anukramanika Parva → Chapter 1, followed by another main Parva; verify each chapter renders Kannada content without navigation/footer text. The website may use both direct chapter lists and Upa Parva lists. New index/chapter caches use `index-v2-*.json` and `chapters-v2/` under ignored `data/runtime/`. No complete-Mahabharata import or automated crawling has run.

**TODO later:** Verify bookmarks, auto-resume, scroll percentage, last paragraph/bottom navigation overlap, Previous/Next, and Android HTTPS PWA installation. These are explicitly deferred, not accepted as passing tests.

## Next work

**UI redesign written on `feature/reader-ui-redesign`, not yet tested or merged.** The layout uses cached real Parva/chapter titles, an estimated visible-text scroll percentage, and the existing bookmarks/resume storage format. It does **not** invent missing chapter numbers or source subtitles. Verify at desktop and Android widths, confirm real source fetching, and test installed PWA over HTTPS before merging or deploying. See `docs/LOCAL_VERIFICATION.md` and `docs/PROGRESS.md`.

A six-paragraph Kannada story draft for `aruni-uddalaka` was prepared privately on 2026-11-15 and compared with the rendered original source on 2026-11-17. All six normalized story paragraphs matched; an approved private JSON and private catalog overlay were prepared **outside GitHub**. The overlay has **not** been installed or tested in the app. The public catalog remains `link_only`. See `docs/FIRST_IMPORT.md` for source hash, private overlay setup, and independent re-import instructions. The Aruni importer now fails closed unless exactly six paragraphs begin and end with the expected original-story text; this is a source-structure guard, **not** proof of textual accuracy. Reference the author's reader at https://vyasaonline.github.io/mahAbhArata/ and its GitHub `content` branch at https://github.com/vyasaonline/mahAbhArata/tree/content only for chapter cross-checking, not automatic replacement of website text. No translated text is committed or deployed by this documentation update; private runtime fetch/cache exists in source but remains unverified. Revision handling and offline text caching remain separate work.

## Project documents

| File | Purpose |
|---|---|
| `CLAUDE.md` | Mandatory Claude Code behavior, restrictions, and short response format |
| `PLAN.md` | MVP scope, phase boundaries, data behavior, manual acceptance |
| `docs/PROGRESS.md` | **Required by `CLAUDE.md`** to know which phase is pending or complete |
| `docs/FIRST_IMPORT.md` | One-story website import and GitHub chapter cross-reference; manual review required |
| `docs/LOCAL_VERIFICATION.md` | Windows/Linux local startup, private overlay install, manual checks, and safe cleanup |
| `docs/ON_DEMAND.md` | Default in-app chapter reading, optional credentials, cache controls, and manual checks |
| `SOURCES_AND_RIGHTS.md` | Original website links and permission questions |
| `prompts/PHASE_XX_*.md` | Existing phase-specific Claude Code instructions |
| `docs/PWA.md` | PWA install, caching scope, and troubleshooting |
| `docs/DEVELOPMENT_LOG.md` | Create/update when phase work is completed; newest entry first |

Avoid extra index/reference files unless project complexity actually requires them.

## Claude Code: start and continue

1. Put `CLAUDE.md`, `README.md`, `PLAN.md`, `SOURCES_AND_RIGHTS.md`, `docs/PROGRESS.md`, and the `prompts/` folder in the project.
2. Phases **00–06 are already written**. The `prompts/PHASE_XX_*.md` files document their original scoped requirements; do **not** restart Phase 00 for the current redesign.
3. For a new explicitly scoped maintenance task such as the reader UI redesign, follow `CLAUDE.md` and current `docs/PROGRESS.md`; apply a phase-prompt `APPROVED` gate only if using that phase prompt.
4. Update progress and development log after each completed task; mark verification **not run** unless actually tested.
5. Review changes on the feature branch before any merge or deployment.

**Important:** Current `CLAUDE.md` forbids executing commands, tests, builds, installs, Git, and deployment. Claude may prepare deployment instructions in Phase 06 but must **not** deploy. You run manual checks and commands separately.

## Phases at a glance

- **00:** Rights/technical feasibility decision.
- **01:** Minimal Flask foundation.
- **02:** Catalog and permitted-content boundary.
- **03:** Kannada reading UI, font/theme settings.
- **04:** Auto-resume and bookmarks.
- **05:** Android-installable PWA.
- **06:** EC2 deployment documentation and safe configuration.

See `PLAN.md` for specific deliverables and acceptance criteria.

## Deployment notes (after Phase 06)

- Runbook: `deploy/DEPLOY_EC2.md` (Amazon Linux 2023, Nginx + Gunicorn + systemd + Let's Encrypt). Config files: `deploy/vyasa-reader.service`, `deploy/nginx-vyasa-reader.conf`. Not run / not verified.

- For Android installation, provide a trusted **HTTPS hostname**. A bare HTTP EC2 public IP is generally insufficient for PWA installation.
- Keep Gunicorn on loopback, expose only Nginx's public web ports, and restrict SSH access.
- Do not expose Flask debug mode, private credentials, or unauthorized translated content.
- Deployment commands and setup steps belong in Phase 06 runbook, **not** in the development instructions Claude executes.

## What is not promised

The author's written permission covers the described personal, non-commercial app use of website text, **not** a blanket open-source license. Supported selected HTML stories and chapters open inside this reader by default and can resume after caching; no bulk download happens on launch. **Original website navigation is always explicit.** PDF-only and unsupported source pages may not render in app. See `docs/CONTENT_ACCESS_DECISION.md` and `PLAN.md` for scoped import and future revision handling.
