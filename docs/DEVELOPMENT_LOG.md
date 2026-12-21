# Development Log

## 2026-12-21 — Dual legacy/interactive chapter extraction (not runtime verified)
- Scope: Read selected chapters from two observed VyasaOnline page layouts while preserving existing privacy, navigation, author attribution and chapter-cache policy.
- Added `chapter_extract.py` with legacy eight-digit shloka marker recognition, newer verse-card and embedded JSON/JSON-literal extraction, ordered verse/translation block construction, and evidence checks. No website text committed.
- Modified `source_html.py` to retain fetched HTML transiently for safe analysis; `on_demand.py` now uses the chapter extractor and refuses to cache heading-only results; `app.py` and `templates/read.html` expose a safe failure reason instead of a silent empty chapter.
- Updated `README.md`, `docs/ON_DEMAND.md`, `docs/PROGRESS.md` to record implementation and remaining limits.
- Verification: Static source review only; no Flask/Python/test/browser execution permitted by repo instructions. Chapter 2's live interactive renderer and Chapter 123's full body **not verified**; external JavaScript loaders may still need site-specific integration.

## 2026-12-21 — Integrate uploaded incomplete 18-Parva metadata and source-style chapter header
- Scope: `feature/reader-ui-redesign` only; author-approved personal-use website metadata and reader UI. No public Kannada translation text or background chapter crawling.
- Imported the user's exact `mahabharata_index.json` and `mahabharata_index.csv` into `data/reference/` as a **snapshot awaiting review**, not an approved complete book: 18 Maha Parvas, Adi 223/225 links, chapters 71 and 154 missing, other 17 Parvas pending.
- Added `index_catalog.py` to read the newer ignored `data/runtime/mah_index_v3/mahabharata_index.json` when available; otherwise bundled reference JSON. Merge URL-derived records with existing cached registry; known menus avoid website index fetches, pending menus fall back to bounded on-demand fetches. CSV is strictly review data.
- Updated chapter screen to show Maha Parva and Upa Parva breadcrumbs, source-supported chapter number/total, and top Previous/Next links, without inventing verse totals or changing source text extraction, Android controls, bookmarking, private text cache, or Original link.
- Modified: `app.py`, `on_demand.py`, `templates/read.html`, `static/style.css`, `static/sw.js`, `README.md`, `PLAN.md`, `docs/PROGRESS.md`, `docs/ON_DEMAND.md`, `docs/LOCAL_VERIFICATION.md`, `docs/PWA.md`, `docs/DEVELOPMENT_LOG.md`.
- Added: `index_catalog.py`, `data/reference/mahabharata_index.json`, `data/reference/mahabharata_index.csv`.
- Verification: Source and uploaded metadata reviewed; GitHub objects created; no Python, Flask, tests, Android or live extraction run. Do not merge/deploy as fully verified.

## 2026-12-20 — Main 18-Parva library default, Individual Stories user setting
- Scope: Default Home library selection and source-linked Upa Parva headings on the same unmerged reader feature branch; preserve existing Android reader layout, click-to-fetch content rights, and original-site opt-in.
- Changes: Home now displays the cached/fetched **18 main Maha Parvas** first, not the selected Stories list. User can select Individual Stories in Home settings, persisted in `vyasa.v1.libraryMode`. Existing chapter resume remains available; new browser profiles start auto-resume disabled so the Main library is visible on launch. Excluded the separate Harivamsha from the default Maha Parva count and versioned the root Parva index cache as v3. For older Parva indexes that link directly to individual chapters, show source-derived Upa Parva names as subheadings; newer linked Upa Parvas retain their own pages.
- PWA: Bumped app-shell cache from v4 to v5; browser text/offline chapter caching unchanged.
- Modified: `on_demand.py`, `app.py`, `templates/home.html`, `templates/source_list.html`, `static/resume.js`, `static/style.css`, `static/sw.js`, `README.md`, `PLAN.md`, `docs/PROGRESS.md`, `docs/ON_DEMAND.md`, `docs/PWA.md`, `docs/LOCAL_VERIFICATION.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: GitHub source and live website index structure inspected. No Flask, Windows, browser, or Android runtime execution; no new translation text published. Manual verification pending.

## 2026-12-20 — Parva/Upa Parva/chapter reading first; UI tests deferred
- Scope: Support full Mahabharata website navigation rather than treating the 59 selected Stories as full book chapters.
- Website structure reviewed: VyasaOnline translations index with 18 Maha Parvas; Adi Parva contains Upa Parva pages and chapter links; older book indexes may list chapters directly. These vary by source page.
- Source-only change: broaden safe link capture in site content; classify only real Parva, Upa Parva, chapter and story URLs; link within in-app navigation; use versioned private index/chapter caches to bypass stale mixed indexes; continue to fetch one selected HTML chapter only and label automatically extracted text unreviewed. No original text committed.
- Deferred TODO: Bookmark persistence, resume, footer overlap, Previous/Next, desktop reading percentage and installed Android HTTPS PWA, plus source revision handling.
- Modified: `source_html.py`, `on_demand.py`, `app.py`, `templates/source_list.html`, `README.md`, `PLAN.md`, `docs/PROGRESS.md`, `docs/ON_DEMAND.md`, `docs/DEVELOPMENT_LOG.md`, `docs/LOCAL_VERIFICATION.md`.
- Verification: Source/web page structure inspection only; app, complete chapter parsing, Windows, Android and EC2 **not run or verified**.

## 2026-12-20 — Screenshot-inspired desktop and Android reader UI (new feature branch)
- Scope: UI-only enhancement on `feature/reader-ui-redesign`; no new content ingestion, translation data, remote API, backend crawler or deployment.
- Summary: Reworked the site shell into desktop left library/Parva/chapter sidebar + central Kannada reading column + right scroll-progress rail, with compact Android header and safe-area-aware fixed bottom Previous/Home/Chapters/Next navigation. Kept the existing Flask routes, permitted click-only HTML chapter loading, attribution/explicit original link, paragraph anchors and localStorage schema. Added real cached Parva/sibling metadata to templates (no invented chapter titles); progress percentage is an **estimate of viewport scroll through content**, not reading verification. Icon-only theme/bookmark controls carry accessibility labels and saved-bookmark feedback.
- PWA: Changed colors to match reader and bumped shell cache from `vyasa-shell-v3` to `vyasa-shell-v4` for CSS/JS updates. Offline **app shell only**, no downloaded translation text caching.
- Modified: `app.py`, `templates/base.html`, `templates/read.html`, `static/style.css`, `static/reader.js`, `static/resume.js`, `static/sw.js`, `static/manifest.webmanifest`, `README.md`, `PLAN.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`, `docs/PWA.md`, `docs/LOCAL_VERIFICATION.md`, `docs/ON_DEMAND.md`.
- Verification: GitHub source diff and static markup/CSS/JS review only. No shell, Python, Flask, Android, PWA installation, browser UI, fetching, automated tests or EC2 execution. Mark runtime and screenshot fidelity **not verified**. Do not merge or deploy without manual checks.

## 2026-12-20 — Synchronize merged reader docs before screenshot UI redesign
- Scope: Documentation-only audit on `feature/reader-ui-redesign` (created from merged `main`, PR #5); no app code, layout, server configuration, or tests changed.
- Source comparison: Checked Flask routes, website HTML parser, private cache, public catalog, templates, CSS, JS state, service worker/manifest, Gunicorn service and deployment instructions against README, PLAN, progress, import, local run, default reader, PWA and deployment docs.
- Corrected: PR #5 merged status, references to the retired `fix/first-story-review-gate` setup branch, obsolete claims that in-app reading needs an overlay/password/mode flag or that Flask has no runtime fetcher, and stale PWA cache wording.
- Clarified: Manual approval for the privately reviewed Aruni JSON is **separate** from default `auto_unreviewed` user-selected HTML previews; public catalog remains `link_only`. Original site opens only on explicit click. Historical `prompts/PHASE_XX_*.md` and prior dated log entries remain unchanged as historical records.
- Reader UI target (still pending): screenshot-inspired desktop navigation/reader/progress columns and mobile fixed-bottom navigation, without fake chapter labels or percentages. Tests and EC2/Android verification still pending.
- Deployment documentation warning: checked-in service uses **two Gunicorn workers**, while the JSON fetch quota is protected only by a per-process lock and is not atomic between workers. Optional HTTP Basic credentials are **not set** in the service, so an unmodified publicly exposed instance would allow anonymous access. No config change or deployment performed.
- Modified: `README.md`, `PLAN.md`, `docs/PROGRESS.md`, `docs/FIRST_IMPORT.md`, `docs/LOCAL_VERIFICATION.md`, `docs/ON_DEMAND.md`, `docs/PWA.md`, `deploy/DEPLOY_EC2.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: GitHub source/documentation review only. No shell, Python, Git CLI, Flask, browser runtime, Android, EC2, or tests executed.

## 2026-11-17 — Make in-app chapter reading the default (same unmerged branch)
- Scope: Reader navigation and optional source-link behavior, replacing the opt-in mode switch.
- Summary: Stories and Parvas lead directly to the in-app source indexes; selecting a supported chapter fetches/caches only that HTML page and renders it in reader. Curated source entries fall back to automatic preview if no approved private copy is available. Original website requires explicit click; unsupported content stays on an in-app notice. Removed `VYASA_ON_DEMAND` requirement and the always-on password prompt. Optional paired HTTP Basic credentials remain for private HTTPS deployment; server-side quota, host allowlist, attribution, preview/review gate, and Git-ignored cache retained.
- Modified: `app.py`, `on_demand.py`, `templates/home.html`, `templates/_items.html`, `templates/source_list.html`, `templates/read.html`, `README.md`, `PLAN.md`, `docs/PROGRESS.md`, `docs/LOCAL_VERIFICATION.md`, `docs/ON_DEMAND.md`, `docs/CONTENT_ACCESS_DECISION.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: Public source structures and GitHub source reviewed; app execution, fetching, bookmarks/resume, Android, EC2 and security testing **not run**; no translation text uploaded to public Git.

## 2026-11-17 — Repair empty VyasaOnline index extraction (same unmerged feature branch)
- Scope: User-reported "Index structure unexpected; no chapters saved" in private on-demand source navigation.
- Cause: The first parser required `entry-content`/`post-content` and `ol > li > a` simultaneously; real WordPress index list links may sit outside that narrow content wrapper or in different lists. A zero-link result triggered the error.
- Fix: Recognize ordered-list anchors without requiring the WordPress content wrapper, plus unordered lists within article/main; exclude navigation/header/footer/aside tags; keep original verified 59-link Kannada Stories index. Root Parva list accepts Parva/Harivamsha entries; chapter lists exclude links back to other Maha Parvas. Error now explains unsupported indexes and points to the original site.
- Sources checked: VyasaOnline Stories in Mahabharata (Kannada), Translations, Adi Parva, and Aruni webpage, 2026-11-17. No copyrighted content committed.
- Modified: `source_html.py`, `on_demand.py`, `README.md`, `docs/ON_DEMAND.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: Website structure and source-only static review; repository code, Flask, Windows runtime, Android, and EC2 **not executed or verified**.

## 2026-11-17 — Opt-in on-demand Kannada HTML chapter loading (same unmerged feature branch)
- Scope: One expressly requested, click-to-fetch website chapter feature for the personal app. No bulk crawling, source-revision overwrites, or automatic catalog approval.
- Summary: Added fixed-host HTTPS WordPress paragraph/index parser and a private metadata/chapter JSON cache under ignored `data/runtime/`; dynamic story index, Parva-to-chapter navigation, curated story fallback, original URL/translator attribution, explicit unreviewed reader-preview notice, bookmarks/resume lookup, per-worker 20-fetch/hour quota, and opt-in HTTP Basic protection for the personal app. PDF/GitHub/third-party content excluded; previews do not change catalog approval.
- Added: `source_html.py`, `on_demand.py`, `templates/source_list.html`, `docs/ON_DEMAND.md`.
- Modified: `app.py`, `.gitignore`, `templates/home.html`, `templates/list.html`, `templates/_items.html`, `templates/read.html`, `README.md`, `PLAN.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`, `docs/LOCAL_VERIFICATION.md`, `docs/FIRST_IMPORT.md`, `docs/PWA.md`, `docs/CONTENT_ACCESS_DECISION.md`.
- Verification: Site indexes and example story/chapter pages inspected via web; GitHub source changes reviewed statically only. Flask fetch/parser behavior, runtime, security, Android and EC2 **not run / not verified**. No private translation committed.

## 2026-11-17 — Local verification instructions (same unmerged feature branch)
- Scope: Document how to run the existing Flask app and verify the privately approved first Kannada story without exposing it in public Git.
- Summary: Added Windows PowerShell and Linux/macOS clone/setup commands, expected route checks, private overlay installation, Kannada/attribution/bookmark/auto-resume test checklist, review-status and missing-content checks, PWA scope limits, and instructions to restore the public catalog. Linked the guide from README and first-import docs. No runtime chapter fetcher, server text cache, or new content import implemented.
- Added: `docs/LOCAL_VERIFICATION.md`. Modified: `README.md`, `docs/FIRST_IMPORT.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: GitHub file/source inspection only. No terminal commands, app runs, tests, Android, or EC2 deployment executed. Approved Kannada text remains outside public GitHub.

## 2026-11-17 — First Kannada story reviewed and approved privately (same unmerged branch)
- Scope: `aruni-uddalaka` text review and private reading enablement package only.
- Summary: Reopened the private six-paragraph draft, compared each paragraph with the visible original story rendered on VyasaOnline (six exact matches after link markup removal and space normalization), checked attribution, original URL, stable IDs, and SHA-256. Prepared separate downloadable **private** ZIP with `review_status: approved` JSON and catalog overlay setting `content_status: approved`. No copyrighted text or approved public-catalog entry committed to GitHub.
- SHA-256: `a448285a02fb0b30e7ba00322afbc041dbeda16bba30331a3dbfeb81acbb040c` (text unchanged).
- Modified documentation: `README.md`, `PLAN.md`, `docs/FIRST_IMPORT.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: six private draft paragraphs compared with manually transcribed rendered source; approved private JSON and catalog parsed/structurally checked. **Raw HTML not byte-compared; repository importer not run; Flask, Android, HTTPS and EC2 runtime tests not run; private overlay not installed or deployed**. Branch remains open pending final review.

## 2026-11-15 — Prepared private Kannada story draft (same unmerged branch)
- Scope: First actual website-text content candidate for `aruni-uddalaka` only.
- Summary: Retrieved the original VyasaOnline story and assembled six Kannada narrative paragraphs in `data/content/aruni-uddalaka.json` with original URL, B.M. Ramesh attribution, chapter cross-reference, stable `p0001`–`p0006` IDs, permission date, SHA-256, and `review_status: pending`. Provided the JSON separately as a private downloadable package. No text was added to GitHub and the public catalog remains `link_only`. The JSON was manually assembled from the retrieved page text, **not** produced by executing the repo importer.
- Source hash: `a448285a02fb0b30e7ba00322afbc041dbeda16bba30331a3dbfeb81acbb040c` (six paragraphs separated by two newlines).
- Modified documentation: `README.md`, `docs/FIRST_IMPORT.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: private JSON parsed and checked for six unique nonempty ordered blocks and consistent hash; no byte-for-byte HTML source comparison, owner sign-off, importer run, Flask runtime, Android or EC2 validation. Content remains pending review, not installed or published.

## 2026-11-15 — First-story source-boundary guard (same unmerged branch)
- Scope: Safe, source-specific extraction for `aruni-uddalaka`; no other chapters or bulk import.
- Summary: Checked the original VyasaOnline story text (six narrative paragraphs) and tightened `scripts/import_selected_story.py`: stop at the “The other stories” section even outside a paragraph, require exactly six paragraphs, and verify beginning/end text before generating private review-pending JSON. The existing explicit approval gate and public `link_only` catalog state remain.
- Modified: `scripts/import_selected_story.py`, `README.md`, `docs/FIRST_IMPORT.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: source inspection and static change review only; importer and runtime tests not run under `CLAUDE.md` project rules. Translation text not downloaded into a private JSON file, reviewed, approved, deployed, or committed.

## 2026-11-15 — Prevent unreviewed imported text from appearing (feature branch)
- Scope: First selected story `aruni-uddalaka` review safeguard before any real translation is enabled.
- Summary: Checked the primary VyasaOnline story page (six narrative paragraphs, then unrelated stories index/comments). Added a Flask content-loader gate requiring `review_status: "approved"` for imported website items with a source URL. Existing original demo without source URL remains unaffected. Updated first-import instructions and stale merged-branch status.
- Modified: `app.py`, `README.md`, `PLAN.md`, `docs/FIRST_IMPORT.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: source-page review and static code review only. Importer not run; translation text not downloaded into a private JSON file, independently compared or enabled; runtime, Android and EC2 not verified. No translation text committed to public GitHub.

## 2026-11-15 — Website one-time story import and chapter references (feature branch)
- Summary: Extended the existing `aruni-uddalaka` importer to support one explicit HTTPS fetch of the original VyasaOnline website story, extracting post paragraphs, ignoring HTML navigation/scripts/comments, and generating private JSON with source URL, author, content hash, chapter cross-reference and `pending` review status. Retained private UTF-8 text import as fallback. No public text or automatic approval.
- References: https://vyasaonline.github.io/mahAbhArata/ and https://github.com/vyasaonline/mahAbhArata/tree/content (chapter `01_Adiparva/003_paushya-parva.md`), for cross-checking only; website story remains primary and permitted source.
- Modified: `scripts/import_selected_story.py`, `docs/FIRST_IMPORT.md`, `README.md`, `PLAN.md`, `SOURCES_AND_RIGHTS.md`, `docs/CONTENT_ACCESS_DECISION.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: website and GitHub source references inspected; importer execution, text extraction, textual comparison, Android/runtime/EC2 verification **not run**. `data/catalog.json` stays `link_only`; no text committed.

## 2026-11-15 — First selected-story import preparation (feature branch)
- Summary: Added manual one-story UTF-8 text importer with source URL, translator attribution, permission date, revision metadata, content hash, stable provisional paragraph IDs, and pending-review status. No scraping, bulk retrieval, or auto-approval. Preserved `aruni-uddalaka` as `link_only`.
- Added: `scripts/import_selected_story.py`, `docs/FIRST_IMPORT.md`.
- Modified: `.gitignore`, `data/catalog.json`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`.
- Verification: source review only; importer not run, Kannada website text not imported/reviewed, Android and EC2 not verified. Prepared on `feat/first-story-import-preparation`; main unchanged.

## 2026-11-15 — Post-merge review findings (fix/post-merge-review-2026-11)
- Summary: Removed duplicate reader.js load, added explicit PWA icon-launch signal for resume, added 192/512 PNG icons matching the SVG, bumped shell cache to v3, made EC2 Nginx restart apply installed configuration, and corrected outdated project docs.
- Modified: `templates/read.html`, `static/resume.js`, `static/manifest.webmanifest`, `static/sw.js`, `deploy/DEPLOY_EC2.md`, `PLAN.md`, `README.md`, `docs/PROGRESS.md`, `docs/PWA.md`, `docs/DEVELOPMENT_LOG.md`
- Added: `static/icons/icon-192.png`, `static/icons/icon-512.png`
- Verification: GitHub source review only; runtime, Android, and EC2 checks not run. Changes are on a branch, not merged.

## 2026-11-15 — Review findings maintenance (branch)
- Summary: Harden catalog/content validation, improve quick-exit progress saving and bookmark offset restore, apply theme on shared layout, restrict service worker cache to listed shell assets, correct stale plan status and EC2 clone-directory conflict.
- Verification: source review only; runtime and Android not tested.


## 2026-11-15 — Permission evidence and documentation alignment
- Summary: Recorded BM Ramesh's 2026-11-10 express permission for the described personal, non-commercial Vyasa Reader website-text use. Added per-item import/attribution gate, manual revision support for Adi Parva, additional recensions and Shastra Samgraha, and separate bounded offline-cache decision. Historical phase completion preserved; no source import or deployment.
- Modified: `docs/CONTENT_ACCESS_DECISION.md`, `SOURCES_AND_RIGHTS.md`, `PLAN.md`, `README.md`, `docs/PROGRESS.md`, `docs/PWA.md`, `CLAUDE.md`, `docs/DEVELOPMENT_LOG.md`
- Evidence: private email retained by owner; no PDF or email addresses committed.
- Verification: documentation reviewed; runtime not run


## 2026-10-29 — Phase 06: EC2 deployment docs
- Summary: Runbook for an existing Amazon Linux EC2 instance: read-only AMI/arch/Python checks (AL2023 path; AL2 flagged as unsupported because its Python 3.7 is too old), Elastic IP and DNS, Security Group (443/80 public, 22 from owner IP, 8000 never public), non-root `vyasa` user and venv, Gunicorn on `127.0.0.1:8000` under systemd, Nginx HTTPS proxy with HTTP redirect, Let's Encrypt via Certbot (dnf or official pip method) with renewal timer, SELinux note, logs, update and rollback, cost factors without amounts, and user-run verification (HTTPS, port 8000 closed, reboot, logs, storage, Android install/resume/offline). No commands run; no AWS changes.
- Added: `deploy/DEPLOY_EC2.md`, `deploy/vyasa-reader.service`, `deploy/nginx-vyasa-reader.conf`
- Modified: `README.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`
- Verification: not run

## 2026-10-29 — Phase 05: PWA
- Summary: Manifest (standalone, scope/start_url `/`, theme and background colors), head tags, and a self-made SVG icon. `/sw.js` route serves `static/sw.js` at root scope with no-cache; it precaches the app shell only, falls back to `/offline` on failed navigations, never caches pages or content, and ignores cross-origin requests. Update prompt with Reload button; cache cleanup on activate. `/offline` page and `docs/PWA.md` (install, localhost/HTTPS, Nginx notes, reinstall/troubleshooting). Blocker: 192/512 PNG icons were not created (no way to write binary files without running commands); the manifest lists the SVG with `sizes: any`.
- Added: `static/manifest.webmanifest`, `static/sw.js`, `static/icons/icon.svg`, `templates/offline.html`, `docs/PWA.md`
- Modified: `app.py`, `templates/base.html`, `static/resume.js`, `static/style.css`, `README.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`
- Verification: not run

## 2026-10-29 — Phase 04: Resume and bookmarks
- Summary: Versioned `vyasa.v1.state` localStorage schema keyed by catalog id and block id (offset ratio, timestamp, per-item positions, bookmarks, auto-resume flag); malformed or old values are discarded or clamped. Debounced scroll save plus flush on visibilitychange, pagehide and link clicks. Restore after `document.fonts.ready`; font changes keep the nearest paragraph. Home auto-redirects only on a fresh session with no same-origin referrer, and only to an item still in the approved catalog; an Auto-resume toggle, Continue Reading button, bookmark list and storage-limits note were added. Link-only items show a no-tracking notice. Demo story extended with more self-written fictional text for testing.
- Added: `static/resume.js`
- Modified: `app.py`, `static/reader.js`, `static/style.css`, `templates/base.html`, `templates/home.html`, `templates/read.html`, `data/content/demo-story.json`, `README.md`, `PLAN.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`
- Verification: not run

## 2026-10-29 — Phase 03: Reader UI
- Summary: Reader column (68ch, rem-based size, generous spacing), Kannada font stack with system fallbacks (no bundled fonts), A-/A+ and light/dark controls saved in versioned localStorage keys, Back to library link. Controls appear only for in-app (approved) content; link-only items show no text. Theme script loads in the head to avoid a flash.
- Added: `static/reader.js`
- Modified: `static/style.css`, `templates/read.html`, `templates/base.html`, `README.md`, `PLAN.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`
- Verification: not run

## 2026-10-29 — Phase 02: Catalog and allowed content
- Summary: Added `/stories`, `/parvas`, and `/read/<item_id>`. `link_only` items show credit and an Open Original button (no auto-redirect); `approved` items load a JSON block file confined to `data/content/`, rendered escaped. Previous/Next within a collection. One fictional, self-written demo story added. No importer or fetcher, since no permission is recorded.
- Added: `data/content/demo-story.json`, `templates/list.html`, `templates/read.html`, `templates/_items.html`
- Modified: `app.py`, `data/catalog.json`, `templates/base.html`, `templates/home.html`, `static/style.css`, `README.md`, `PLAN.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`
- Verification: not run

## 2026-10-29 — Phase 00: Source and rights (reconciliation)
- Summary: Added content decision (`link_only`; rights not verified) from summarized fetches of the stories index, Parvas index, one story page, contact page, and GitHub repo. No Parva/chapter page inspected. No text copied. Corrected PLAN status and PROGRESS order; Phase 01 was implemented before Phase 00, now reconciled; next is Phase 02.
- Added: `docs/CONTENT_ACCESS_DECISION.md`
- Modified: `PLAN.md`, `docs/PROGRESS.md`, `docs/DEVELOPMENT_LOG.md`
- Verification: not run

## 2026-10-29 — Phase 01: Flask foundation
- Summary: Minimal Flask app with `/`, `/health`, 404 page, and a tolerant JSON catalog loader. Link-only fixture with 3 metadata entries (VyasaOnline URLs); no story text copied. Mobile-first, accessible styling with Kannada font stack.
- Added: `app.py`, `requirements.txt`, `data/catalog.json`, `templates/base.html`, `templates/home.html`, `templates/404.html`, `static/style.css`, `docs/DEVELOPMENT_LOG.md`
- Modified: `README.md`, `docs/PROGRESS.md`
- Note: Phase 00 (rights) not yet done; all entries are `link_only`.
- Verification: not run
