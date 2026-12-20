(function () {
  var KEY = "vyasa.v1.state";
  var SESSION = "vyasa.v1.session";
  var ID = /^[A-Za-z0-9_-]{1,64}$/;

  function has(obj, key) { return Object.prototype.hasOwnProperty.call(obj, key); }
  function readUrl(item, block) { return "/read/" + encodeURIComponent(item) + (block ? "#" + block : ""); }

  function clean(p) {
    if (!p || typeof p !== "object" || !ID.test(p.item) || !ID.test(p.block)) return null;
    var ratio = typeof p.ratio === "number" && p.ratio >= 0 ? Math.min(p.ratio, 1) : 0;
    var text = typeof p.text === "string" ? p.text.slice(0, 80) : "";
    return { item: p.item, block: p.block, ratio: ratio, t: Number(p.t) || 0, text: text };
  }

  function load() {
    var s = null;
    try { s = JSON.parse(localStorage.getItem(KEY)); } catch (e) { s = null; }
    if (!s || typeof s !== "object" || s.v !== 1) s = {};
    return {
      v: 1,
      auto: s.auto === true,
      last: clean(s.last),
      items: s.items && typeof s.items === "object" && !Array.isArray(s.items) ? s.items : {},
      bookmarks: Array.isArray(s.bookmarks) ? s.bookmarks.map(clean).filter(Boolean) : []
    };
  }

  function save(s) {
    var keys = Object.keys(s.items);
    if (keys.length > 100) {
      keys.sort(function (a, b) { return ((s.items[a] || {}).t || 0) - ((s.items[b] || {}).t || 0); });
      delete s.items[keys[0]];
    }
    try { localStorage.setItem(KEY, JSON.stringify(s)); return true; } catch (e) { return false; }
  }

  // The installed-app start URL marks home-screen launches even if sessionStorage survives.
  var appLaunch = location.pathname === "/" && new URLSearchParams(location.search).get("launch") === "pwa";
  var fresh = false;
  try { fresh = !sessionStorage.getItem(SESSION); sessionStorage.setItem(SESSION, "1"); } catch (e) { fresh = false; }
  if (document.referrer.indexOf(location.origin + "/") === 0 && !appLaunch) fresh = false;
  if (appLaunch) {
    fresh = true;
    history.replaceState(null, "", location.pathname);
  }

  function reader(box, item) {
    var blocks = box.querySelectorAll("[id]");
    var ready = false, dirty = false, timer = null, keep = null;

    function current() {
      for (var i = 0; i < blocks.length; i++) {
        var r = blocks[i].getBoundingClientRect();
        if (r.bottom > 0) {
          var ratio = r.top < 0 && r.height ? Math.min(1, -r.top / r.height) : 0;
          return { item: item, block: blocks[i].id, ratio: ratio, t: Date.now() };
        }
      }
      return blocks.length ? { item: item, block: blocks[blocks.length - 1].id, ratio: 1, t: Date.now() } : null;
    }
    function apply(p) {
      var el = p && document.getElementById(p.block);
      if (!el && p && blocks.length) {
        var old = clean(load().items[item]);
        el = old && document.getElementById(old.block);
        if (!el) el = blocks[0];
        p = { block: el.id, ratio: 0 };
      }
      if (!el || !box.contains(el) || (el === blocks[0] && p.ratio === 0)) return;
      var r = el.getBoundingClientRect();
      window.scrollTo(0, window.scrollY + r.top + r.height * p.ratio);
    }
    function updateProgress() {
      var meter = document.getElementById("reading-progress");
      var label = document.getElementById("reading-percent");
      if (!meter || !label || !blocks.length) return;
      var first = blocks[0].getBoundingClientRect();
      var last = blocks[blocks.length - 1].getBoundingClientRect();
      var start = first.top + window.scrollY;
      var end = last.bottom + window.scrollY;
      var cursor = window.scrollY + window.innerHeight * 0.25;
      var percent = Math.max(0, Math.min(99,
        Math.round(100 * (cursor - start) / Math.max(1, end - start))));
      if (last.bottom <= window.innerHeight * 0.9) percent = 100;
      meter.value = percent;
      label.textContent = percent + "% ಓದಲಾಗಿದೆ";
    }
    function flush() {
      clearTimeout(timer);
      if (!ready || !dirty) return;
      dirty = false;
      var p = current();
      if (!p) return;
      var s = load();
      s.last = p;
      s.items[item] = p;
      save(s);
    }

    window.addEventListener("scroll", function () {
      if (!ready) return;
      updateProgress();
      dirty = true;
      clearTimeout(timer);
      timer = setTimeout(flush, 600);
    }, { passive: true });
    document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") { dirty = true; flush(); } });
    window.addEventListener("pagehide", function () { dirty = true; flush(); });
    document.addEventListener("click", function (e) { if (e.target.closest && e.target.closest("a")) { dirty = true; flush(); } }, true);
    document.addEventListener("vyasa:beforefont", function () { keep = current(); });
    document.addEventListener("vyasa:afterfont", function () {
      apply(keep); updateProgress(); dirty = true; flush();
    });
    window.addEventListener("resize", updateProgress);

    var btn = document.getElementById("bookmark");
    if (btn) btn.addEventListener("click", function () {
      var p = current();
      if (!p) return;
      p.text = document.getElementById(p.block).textContent.trim().slice(0, 80);
      var s = load();
      s.bookmarks = s.bookmarks.filter(function (b) { return b.item !== p.item || b.block !== p.block; });
      s.bookmarks.unshift(p);
      s.bookmarks = s.bookmarks.slice(0, 50);
      var savedOk = save(s);
      btn.textContent = savedOk ? "♥" : "♡";
      btn.setAttribute("aria-label", savedOk ? "ಓದುವ ಸ್ಥಳ ಉಳಿಸಲಾಗಿದೆ" : "ಓದುವ ಸ್ಥಳ ಉಳಿಸಲಾಗಲಿಲ್ಲ");
      btn.title = savedOk ? "Bookmarked" : "Could not save bookmark";
      var feedback = document.getElementById("bookmark-feedback");
      if (feedback) feedback.textContent = savedOk ?
        "ಓದುವ ಸ್ಥಳ ಉಳಿಸಲಾಗಿದೆ" : "ಓದುವ ಸ್ಥಳ ಉಳಿಸಲಾಗಲಿಲ್ಲ";
    });

    if ("scrollRestoration" in history) history.scrollRestoration = "manual";
    var hash = location.hash.slice(1);
    var saved = load();
    var bookmark = saved.bookmarks.find(function (b) { return b.item === item && b.block === hash; });
    var start = ID.test(hash) ? (bookmark || { block: hash, ratio: 0 }) : clean(saved.items[item]);
    var fonts = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    fonts.then(function () {
      requestAnimationFrame(function () {
        apply(start);
        if (ID.test(hash)) history.replaceState(null, "", location.pathname);
        ready = true;
        dirty = true;
        flush();
        updateProgress();
      });
    });
  }

  function showBookmarks(list, empty, titles) {
    var s = load();
    list.textContent = "";
    empty.hidden = s.bookmarks.length > 0;
    s.bookmarks.forEach(function (b, i) {
      var li = document.createElement("li");
      var ok = has(titles, b.item);
      var link = document.createElement(ok ? "a" : "span");
      link.textContent = ok ? titles[b.item] : "Item no longer available";
      if (ok) link.href = readUrl(b.item, b.block);
      var small = document.createElement("small");
      small.textContent = b.text;
      var del = document.createElement("button");
      del.type = "button";
      del.textContent = "Remove";
      del.addEventListener("click", function () {
        var s2 = load();
        s2.bookmarks.splice(i, 1);
        save(s2);
        showBookmarks(list, empty, titles);
      });
      li.appendChild(link);
      li.appendChild(small);
      li.appendChild(del);
      list.appendChild(li);
    });
  }

  function home(box) {
    var mode = document.getElementById("library-mode");
    if (mode) {
      var stored = null;
      try { stored = localStorage.getItem("vyasa.v1.libraryMode"); } catch (e) {}
      mode.value = stored === "stories" ? "stories" : "parvas";
      function showLibrary() {
        document.getElementById("parvas").hidden = mode.value !== "parvas";
        document.getElementById("stories").hidden = mode.value !== "stories";
      }
      mode.addEventListener("change", function () {
        try { localStorage.setItem("vyasa.v1.libraryMode", mode.value); } catch (e) {}
        showLibrary();
      });
      showLibrary();
    }
    var titles = {};
    try { titles = JSON.parse(box.getAttribute("data-items")) || {}; } catch (e) { titles = {}; }
    var s = load();
    var last = s.last && has(titles, s.last.item) ? s.last : null;
    if (last && s.auto && fresh) { location.replace(readUrl(last.item)); return; }

    if (last) {
      var go = document.getElementById("resume-go");
      go.querySelector("a").href = readUrl(last.item);
      go.querySelector("span").textContent = titles[last.item];
      go.hidden = false;
      document.getElementById("resume-empty").hidden = true;
    }
    var auto = document.getElementById("auto-resume");
    auto.checked = s.auto;
    auto.addEventListener("change", function () {
      var s2 = load();
      s2.auto = auto.checked;
      save(s2);
    });
    showBookmarks(document.getElementById("bookmarks"), document.getElementById("bookmarks-empty"), titles);
  }

  function offerUpdate(worker) {
    var bar = document.createElement("div");
    bar.className = "update";
    bar.textContent = "A new version is available. ";
    var btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = "Reload";
    btn.addEventListener("click", function () { worker.postMessage("skipWaiting"); });
    bar.appendChild(btn);
    document.body.appendChild(bar);
  }

  if ("serviceWorker" in navigator) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register("/sw.js", { scope: "/" }).then(function (reg) {
        if (reg.waiting && navigator.serviceWorker.controller) offerUpdate(reg.waiting);
        reg.addEventListener("updatefound", function () {
          var w = reg.installing;
          if (w) w.addEventListener("statechange", function () {
            if (w.state === "installed" && navigator.serviceWorker.controller) offerUpdate(w);
          });
        });
      }).catch(function () {});
    });
    var hadController = !!navigator.serviceWorker.controller;
    navigator.serviceWorker.addEventListener("controllerchange", function () { if (hadController) location.reload(); });
  }

  var box = document.querySelector(".reader[data-item]");
  if (box && ID.test(box.getAttribute("data-item"))) reader(box, box.getAttribute("data-item"));
  var resume = document.getElementById("resume");
  if (resume) home(resume);
})();
