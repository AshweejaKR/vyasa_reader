# Phase Progress — Vyasa Reader

Current phase: **All planned phases (00–06) written**
Current status (2026-12-20): **PR #5 merged into `main`; redesigned mobile Kannada reader has been visually observed in user screenshots on Android Chrome. Full Mahabharata Parva/Upa Parva/chapter parsing improvements are source-only on the unmerged redesign branch, not live-verified. Private chapter cache, explicit Original link, optional password and unreviewed notice remain. The approved Aruni overlay is private/uninstalled; EC2 and HTTPS PWA are unverified.**

Note: Phase 01 was implemented before Phase 00; the sequence is now reconciled. Phase 00 originally used `link_only`; 2026-11-10 author permission now allows the described personal-app website-text use. Existing catalog items remain `link_only` until individually imported.

| Phase | Status |
|---|---|
| 00 — Source and rights | Complete (decision updated with 2026-11-10 written permission; integration not started) |
| 01 — Flask foundation | Complete (written; verification not run) |
| 02 — Catalog and content | Complete (written; verification not run) |
| 03 — Reader UI | Complete (written; verification not run) |
| 04 — Resume and bookmarks | Complete (written; verification not run) |
| 05 — PWA | Complete (written; 192/512 PNG and SVG icons present; Android verification not run) |
| 06 — EC2 deployment docs | Complete (runbook and config written; not deployed; verification not run) |

Rules: Change only the requested phase after approval. Mark complete only after its deliverables are written. Record runtime verification separately; never assume commands or tests were run. Update `docs/DEVELOPMENT_LOG.md` after each completed implementation task.

## Post-permission work (pending; not a completed phase)

- [x] Prepared one-story manual importer and per-item attribution for `aruni-uddalaka`; merged to main (2026-11-15).
- [x] One-time direct website-fetch importer and source references merged to main (PR #4; importer not run; 2026-11-15).
- [x] Inspected primary source page: six narrative paragraphs plus unrelated index/comments. Added server-side imported-text review gate on branch `fix/first-story-review-gate` (not run; 2026-11-15).
- [x] Strengthened one-story importer on the **same branch**: stop at “The other stories”; require exactly six paragraphs and known opening/closing text. Static review only; no private JSON generated and no runtime checks run (2026-11-15).

- [x] Prepared private six-paragraph `aruni-uddalaka.json` from retrieved VyasaOnline text with source URL, attribution, import time, and SHA-256 (2026-11-15); repo importer not executed.
- [x] Compared six of six paragraphs with manually captured plain text of the rendered original webpage; all matched after removing link formatting/normalizing spaces. Approved content JSON and private catalog overlay prepared separately on 2026-11-17; **not committed to Git**.
- [x] Reviewed and approved first story **in private overlay only**; public catalog intentionally stays `link_only`.
- [x] Published Windows-first local setup and verification instructions in `docs/LOCAL_VERIFICATION.md` (documentation only, 2026-11-17).
- [x] Implemented opt-in private HTML-index/story/chapter loading and ignored server cache with HTTP Basic access control, per-worker fetch quota, source validation, unreviewed preview notice, and reader resume support on the same branch (2026-11-17). **Static source only; runtime not run/verified**. See `docs/ON_DEMAND.md`.
- [x] Source fix for reported empty-index error: broadened list link extraction outside specific WordPress post containers, preserved the verified 59-story index, and avoided redundant Parva footer links in chapter lists (2026-11-17). Source inspection/static review only; user runtime still unverified.
- [x] Updated default reading flow: Stories/Parvas open in-app indexes, selected HTML chapters display in reader, original links are explicit, password is optional, no `VYASA_ON_DEMAND` flag (2026-11-17; source only, not run).
- [x] PR #5 merged into `main` on 2026-12-20; the reader redesign branch was created from that merged commit. Historical mentions of the old feature branch in dated log entries do not imply current work is unmerged.
- [x] Reconciled current project documentation with the merged code before UI redesign (2026-12-20; docs only, source inspection; runtime not run).
- [x] Implemented screenshot-inspired desktop library/reader/progress layout and mobile fixed Previous/Home/Chapters/Next navigation; retained A−/A+, theme, bookmark, original-source link and existing resume storage. Progress is an estimated viewport percentage; chapter names come only from cached source metadata (2026-12-20, source only).
- [ ] **TODO — deferred:** Test bookmarks persistence, last-paragraph visibility, Previous/Next, auto-resume, desktop reading percentage, and actual HTTPS PWA installation; initial Android screenshot checks showed the new Kannada mobile layout. Functional verification remains pending.
- [ ] **TODO — deferred:** Validate chapter text revisions and bookmark/paragraph anchor stability; PWA offline content still shell-only.
- [x] Prioritized full Mahabharata chapter flow over deferred UI polishing (2026-12-20).
- [x] Prepared source-only Parva → available Upa Parva → chapter navigation with filtered real VyasaOnline links and v2 index/chapter cache, preserving single-page fetch and explicit Original choice (2026-12-20; **runtime not run**).
- [x] Implemented default **Home = Main 18 Maha Parvas**, optional persistent **Individual Stories** preference, source-title Upa Parva headings for older direct-chapter lists, and separate Harivamsha exclusion (2026-12-20; source only, **not tested**).
- [x] Integrated uploaded index **metadata only** in `data/reference/mahabharata_index.json` and `.csv` (18 root Parvas; Adi 223/225; pending other 17), with runtime-JSON preference, bounded live fallback for pending indexes, stable URL-derived chapter IDs, and author-style chapter breadcrumbs/position/top navigation on the feature branch (2026-12-21; static source only).
- [x] Added source-only dual HTML chapter extraction (old numbered verses and translations; new recognized verse cards and embedded JSON), strict verse/Kannada validation, and readable failure reason on empty content (2026-12-21). No site HTML fixtures, runtime commands, or browser tests executed; JavaScript-only external loaders remain unsupported.
- [ ] **Priority 1 — NOT VERIFIED:** Run Adi Chapter 2 (new layout) and Chapter 123 (old format) on Windows/Android. Compare opening/middle/ending shlokas and Kannada translations with original sources. Capture real HTML or site data requests if Chapter 2 remains unavailable; do not mark all chapters working.
- [ ] **Priority 2 — NOT VERIFIED:** Complete source index and inspect Adi chapters 71 and 154, then Sabha and remaining 16 Parvas. Current snapshot has 223/1,995 chapter URLs.
- [ ] **Priority 2 — NOT VERIFIED:** New top Previous/Next crosses Upa Parva boundary only where adjacent chapter metadata exists. Test Android/desktop readability, full text extraction, chapter source attribution, old bookmarks and resume. Existing UI/PWA TODO remains deferred.
- [ ] Install approved private JSON plus private catalog overlay into a checkout and confirm `/read/aruni-uddalaka` displays correctly.
- [ ] Manual reader/resume/bookmark checks and handling of revised paragraph anchors.
- [ ] Manual revision refresh for Adi Parva, additional recensions, and Shastra Samgraha when available.
- [ ] Separately decide bounded offline text caching; existing PWA caches shell only.
- [ ] HTTPS/Android/EC2 verification (including PNG icons and app-icon resume); none run.

Permission evidence: private email reply dated 2026-11-10; do not commit correspondence or personal addresses.
