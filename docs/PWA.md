# PWA — Install and Troubleshooting (Phase 05; not run / not verified)

## What is cached

- App shell only: `/offline`, `static/style.css`, `static/reader.js`, `static/resume.js`, the manifest, and the SVG/192px/512px PNG icons (cache `vyasa-shell-v5` in `static/sw.js`).
- Story pages, catalog pages, and `data/content` text are **not** cached by the service worker. **Default in-app reading** may fetch a selected permitted VyasaOnline HTML page into Flask's **private server** cache under `data/runtime/`, but that is **not offline browser/PWA content caching**. The service worker does not fetch or cache story pages, PDFs, or external links; cross-origin requests are ignored.
- Offline, a page navigation shows `/offline` ("You are offline"). Saved position and bookmarks stay in localStorage but cannot open stories without a connection.
- Written permission for limited offline caching in the described personal app was received 2026-11-10. **No text cache is implemented yet.** Consider bounded, versioned same-origin caching of reviewed approved items in a separate task; support cache invalidation/removal and do not cache third-party images or PDFs.

**UI status (2026-12-20):** Screenshot-inspired desktop sidebars + progress rail and mobile compact header + fixed bottom Previous/Home/Chapters/Next navigation are now coded on `feature/reader-ui-redesign`. The progress percentage is an **estimate from scroll position**, not a stored reading-completion record. Android installation, dark/light, font, mobile safe-area spacing, bookmarks, resume and chapter navigation remain **not run / not verified**.

**Home preference:** Main 18-Parva library initially selected; users may change to Individual Stories, saved as `vyasa.v1.libraryMode`. Automatic resume remains optional and starts off for new profiles, avoiding unexpected redirection from the default Main library. No browser content caching introduced.

## Requirements

- Chrome requires **HTTPS** for service workers and install. `http://localhost` and `http://127.0.0.1` also work for development.
- A public plain-HTTP EC2 IP does **not** give a standard installable PWA. Use an HTTPS hostname (Phase 06).
- The service worker is served at `/sw.js` (scope `/`) with `Cache-Control: no-cache`. Behind Nginx, proxy `/sw.js` and `/static/` to Gunicorn without adding long cache headers to `/sw.js`, and serve the app at the site root (not a sub-path), since `scope` and `start_url` are `/`.

## Install on Android Chrome

1. Open the HTTPS address in Chrome and wait for the page to load (reload once so the service worker takes control).
2. Menu (three dots) > **Install app** (or **Add to Home screen** > **Install**).
3. Open Vyasa Reader from the home screen icon; it should open without the address bar. The manifest start URL `/?launch=pwa` signals an app-icon launch for auto-resume and the app clears the marker before normal navigation. Android behavior remains unverified.

## Updates

When `sw.js` changes (bump `CACHE` in `static/sw.js` whenever shell files change), the new worker waits. The app shows "A new version is available" with a **Reload** button; the page reloads once the new worker is active.

## Remove, reinstall, troubleshoot

1. Remove: long-press the app icon > **Uninstall** (or Chrome menu > Settings > Apps).
2. Clear data: Chrome > Settings > Site settings > All sites > this site > **Clear & reset**. This also deletes saved position and bookmarks.
3. Reinstall by repeating the install steps.
4. No install option: confirm the address is HTTPS (or localhost) and that `/static/manifest.webmanifest` and `/sw.js` load. On desktop Chrome, check DevTools > Application > Manifest / Service Workers.
5. Stale files: DevTools > Application > Service Workers > Unregister, then reload.

## Icon note

The project includes an original SVG book icon plus matching 192x192 and 512x512 PNG icons (`static/icons/`). The manifest lists all three; PNG and Android launcher rendering are not yet device-verified.
