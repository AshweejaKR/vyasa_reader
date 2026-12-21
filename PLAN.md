# PLAN.md — Vyasa Reader

**Status (2026-12-20):** Phases 00–06 written. PR #4 and PR #5 merged into `main` (PR #5 on 2026-12-20). Default user-selected HTML story/chapter fetching, local server caching, optional HTTP Basic protection and explicit Original links are coded; live fetching, Android and EC2 remain unverified. The reviewed six-paragraph `aruni-uddalaka` **private overlay** is not committed or deployed. The screenshot-style reader layout is now coded on `feature/reader-ui-redesign` but remains untested, unmerged, and undeployed.

## Goal

Build an independent, Android-first Kannada Mahabharata reader that also works on PC. Host on an existing AWS EC2 instance. On reopening the installed app, resume the last **in-app** story near the saved paragraph. This is **not** an official VyasaOnline app.

## MVP

- Browse a small, curated catalog: Kannada stories and Parva/chapter links.
- Read **permitted** content in a clean, responsive layout; large Kannada text, font controls, dark/light mode, Previous/Next.
- Save the last in-app item and paragraph position automatically in browser `localStorage`; offer optional auto-resume (off for new users), Continue Reading and bookmarks.
- Install as an Android PWA over HTTPS; use a home-screen icon and basic offline app shell.
- Work on mobile and desktop. Progress is **device/browser-specific**, not synchronized.

**Out of scope:** Database, user accounts/cloud sync, React, bulk scraping, AI features, analytics, unrelated commercial redistribution, and third-party media without separate rights. Optional HTTP Basic access protection is available for private deployments; not a user-account system.

## Content-rights gate

- Use `SOURCES_AND_RIGHTS.md` for known URLs and unknown permissions.
- Public accessibility or a public GitHub repository **does not** prove reuse rights.
- Website-text permission is recorded in `docs/CONTENT_ACCESS_DECISION.md` (2026-11-10). Keep existing entries `link_only` until each is individually imported, attributed, and reviewed.
- Import selected website text under the documented personal, non-commercial permission. Preserve BM Ramesh / VyasaOnline attribution and original URLs. Exclude third-party illustrations/PDFs and broad GitHub reuse pending separate confirmation.
- External pages may open in a browser; **the app cannot reliably resume exact scroll position on VyasaOnline**. Do not promise it.

## Minimal stack

- Server: Python 3 + Flask; Gunicorn for production.
- Client: server-rendered HTML, plain CSS/JavaScript; no frontend framework or build step.
- Data: curated JSON catalog and permitted plain-text/JSON paragraphs; no database.
- State: versioned `localStorage` for settings, bookmarks, and reading progress.
- Deployment: existing Amazon Linux EC2, Nginx, HTTPS, systemd.

## Phase plan

| Phase | Scope | End deliverable |
|---|---|---|
| **00** | Review source structure, reuse rights, and alternatives; no app code | `docs/CONTENT_ACCESS_DECISION.md`; default `link_only` unless permission is proven |
| **01** | Minimal Flask app, homepage, small catalog, basic error handling | Server source and minimal template/assets; no content copying |
| **02** | Stories/Parvas catalog, approved-vs-link-only rendering, Previous/Next | Ordered navigation and safe content boundary |
| **03** | Mobile/PC reader UI, readable Kannada, font size, dark mode | Responsive reading interface; settings saved locally |
| **04** | Save/restore item + paragraph position; bookmarks | Auto-resume on app-icon launch; explicit navigation always wins |
| **05** | Manifest, icons, service worker, install flow | HTTPS-installable PWA and offline shell only |
| **06** | EC2 deployment instructions/configuration | Deployment runbook for Gunicorn + Nginx + systemd + HTTPS |

**Phase prompts:** `prompts/PHASE_00_SOURCE_AND_RIGHTS.md` through `prompts/PHASE_06_EC2_DEPLOY.md` in this project. Implement only one explicitly requested phase. No later-phase work.

## Post-permission work (one scoped task at a time)

1. **Permission and metadata:** Record the private evidence reference and per-item attribution/source URL. No permission PDF or email addresses in public Git.
2. **Selected website-text import:** Prepare a single, manual or one-time website-HTTPS retrieval path; preserve paragraph structure, escape source HTML, keep stable IDs, and review each item before switching `link_only` to `approved`. The short VyasaOnline story is the primary permitted source; the author's GitHub `content` branch and hosted reader are chapter references, not interchangeable text or broad reuse licenses.
3. **Reader validation:** Manually check Kannada rendering, Previous/Next, bookmarks, auto-resume, and fallbacks after text revisions. Existing implementation remains unverified.
4. **Revisions:** Support manual refresh and source version metadata for revised Adi Parva, additional recension material, and Shastra Samgraha when published. Avoid unattended scraping; keep a rollback path.
5. **Offline content:** Extend app-shell-only caching to selected approved same-origin text only after bounded storage, invalidation, versioning, and removal handling are designed and approved.
6. **PWA/deployment:** Supply PNG icons and manually verify HTTPS installation, Android reopen, offline behavior, and EC2 security. No deployment implied by document updates.

Default in-app, user-selected HTML chapter reading and a private server cache are implemented as **source only** (2026-11-17); no special mode switch or mandatory reader login. The Original link is opt-in. This does not auto-approve catalog items, crawl all chapters, expand public reuse rights, or replace manual review. See `docs/ON_DEMAND.md`. Runtime behavior remains unverified.

The numbered maintenance items remain proposed unless expressly completed in `docs/PROGRESS.md`; the default in-app click-to-fetch feature is already source-implemented but **not runtime-verified**. Preserve the simple Flask + JSON architecture and work on one scoped task at a time.

## Reader UI redesign — source implemented, verification pending

The user's supplied desktop/mobile screenshots guide this branch's visual design. Source code is written; do **not** treat screenshot match, real reading progress, Android rendering, or PWA deployment as verified.

- Desktop: chapter/story navigation sidebar on the left, focused Kannada reader in the middle, reading-progress/bookmark sidebar on the right.
- Mobile: compact header, readable central story column, **fixed bottom Previous / Home / Chapters / Next** navigation that does not obscure content.
- Controls: keep font A−/A+, theme, bookmark, Previous/Next, explicit **View original on VyasaOnline**, progress/resume behavior, safe unreviewed notice, and keyboard/touch accessibility.
- The sidebar uses cached Parva/collection titles and real sibling chapter entries. The percentage is an **approximation computed from the current reader viewport/scroll position**, not backend completion history. No fabricated chapter numbers, translations or subtitles.
- Preserve current Flask routes, persisted localStorage schema, fetch limits, private approved-content gate, Git-ignored server cache, and personal-use rights boundary.
- Acceptance still pending: manual desktop/Android behavior, index accuracy, chapter fetch quality, previous/next, scroll percentage, bookmarks, resume, and HTTPS PWA installation. **Defer UI polish checks while the full Mahabharata Parva/Upa Parva/chapter flow is validated.**

## Metadata index and chapter display — scoped source update 2026-12-21

- Commit the owner's **index metadata only** JSON/CSV under `data/reference/`; they are reviewable but incomplete (18 Parvas, 223/1,995 linked chapters, Adi chapters 71 and 154 absent, other 17 Parvas pending).
- Prefer an updated ignored `data/runtime/mah_index_v3/mahabharata_index.json` when present; otherwise use bundled reference JSON. Menus for indexed items are local; pending indexes use the existing bounded, one-page on-demand site fetcher. CSV is manual evidence only.
- Match updated original chapter presentation with real Maha Parva/Upa Parva breadcrumb hierarchy, chapter position and top Previous/Next controls. Preserve mobile bottom navigation, typography, privacy, source rights and optional Original link. Do not infer untranslated verse bodies or shloka totals.
- Runtime, updated page visual fidelity, all 18 Parva indexes, and Kannada shloka extraction are **not verified**. No chapter text was added to public Git.

## Main reader default and alternate stories mode — source implemented

- **Default Home selection:** Main Mahabharata (18 Maha Parvas), then source-linked Upa Parvas and Chapters. The index is loaded once into private server cache on Home; chapter text fetches only upon selection.
- **User setting:** Select Individual Stories on Home to switch the displayed collection. Preference persists in device localStorage as `vyasa.v1.libraryMode`; direct Stories and Parvas URLs remain accessible. Never conflate the selected 59 Stories with the 18 main books. The website's in-progress Harivamsha is excluded from the default 18.
- **Existing automatic resume:** User-selectable and retained for existing saved preferences, but off for new users so opening the app shows the Main library.
- **Older source chapters:** Group direct chapter links by actual Upa Parva prefixes in source titles; newer pages use linked Upa Parva indexes. This does not create fabricated source URLs.
- **Runtime:** No Flask/Android or full source-parse testing conducted for this change. Record as pending before merge.

## Current content-reading priority — source implementation prepared

- Target path: **Maha Parvas (18) → Upa Parva if the source offers one → actual chapter text inside Vyasa Reader**. The separate 59-story list is not the full epic.
- Source index rules: allow only VyasaOnline HTTPS, recognize Parva/Upa Parva/chapter URL patterns, reject cross-linked unrelated Parvas, footers, PDFs and unsupported pages. Never invent chapter numbers or contents.
- Selected chapter: fetch only on click; parse Kannada paragraph text, save a private `auto_unreviewed` preview, link to VyasaOnline only by explicit choice. Keep reviewed overlays separate and original content out of public Git.
- Old index/chapter cache layouts are superseded by v2 paths to prevent mixed legacy results. Existing resume/bookmark IDs are still based on source URLs.
- **Pending manual validation:** Parva and chapter index structure across the website's old/new layouts, complete translated bodies, and accurate navigation in a real running browser; do not mark source-only work production-ready.

## Strict implementation workflow

1. Use `CLAUDE.md` as the coding and execution policy. Read `README.md`, `PLAN.md`, `SOURCES_AND_RIGHTS.md`, `docs/PROGRESS.md`, and **only** the selected phase prompt/relevant files. Do not read unrelated docs.
2. Check `docs/PROGRESS.md`. Start with Phase 00. Never infer completion from file names alone.
3. Each existing phase prompt requires a brief proposed change list and user reply **`APPROVED`** before edits. No edits at this approval gate.
4. After approval, edit only current-phase files. Prefer functions, existing modules, few dependencies, and roughly 150 lines per source file (soft limit). No factories, unnecessary layers, tests, mocks, or demos.
5. Never execute shell/Python, builds, tests, installs, Git, or deployment commands under the current `CLAUDE.md`. Make source/documentation changes only. Never claim runtime checks passed.
6. Update `docs/PROGRESS.md` and prepend a brief entry in `docs/DEVELOPMENT_LOG.md` after completed phase work. Record verification as **not run** unless separately verified. Stop.

**Conflict rule:** `CLAUDE.md` restrictions take priority if a phase prompt conflicts with command-execution or other restrictions. Preserve the phase's actual feature scope and approval gate.

## Reader state and behavior

- Save `last_item_id`, stable paragraph anchor, relative offset, and update time under a versioned local key.
- Save on meaningful navigation, throttled/debounced scroll, and page hide. Restore after text/fonts settle; fall back safely if text or anchor changed.
- Auto-resume only on a fresh app launch, not when the user deliberately selects a different story.
- Use safe text rendering; never inject arbitrary third-party HTML or run remote scripts.

## Manual acceptance (not automated by Claude)

- [ ] Kannada text readable on Android and desktop; font/theme controls work.
- [ ] Close/reopen installed app: last **in-app** story and nearby paragraph return.
- [ ] Explicitly selected chapter does not get overridden by saved progress.
- [ ] Supported HTML items open inside the app when selected; the Original site opens **only on an explicit click**. Unsupported items remain in app with an unavailable notice and optional Original link. No external-page scroll-resume claim.
- [ ] Storage cleared/private mode gracefully loses saved position.
- [ ] Installed HTTPS PWA launches standalone; offline shell handles missing content.
- [ ] EC2 uses HTTPS, keeps Gunicorn private, and restarts after reboot.

## File policy

Create files only as each phase needs them. No big skeleton up front. Keep `README.md` for usage, `PLAN.md` for scope, `docs/PROGRESS.md` for phase state, and `docs/DEVELOPMENT_LOG.md` for completed work. No `CHANGELOG.md` updates unless requested.
