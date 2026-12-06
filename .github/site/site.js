// Site behaviour: theme toggle, math, quiz answer toggle, remembered checklists,
// print layout and search. Loaded at the end of every page.
(function () {
  var root = document.documentElement;

  // Offline: a service worker saves each page you open so it loads without internet.
  // (Only on the published https site; it doesn't run from local files.)
  if ("serviceWorker" in navigator && location.protocol === "https:") {
    var me = document.currentScript && document.currentScript.src;
    if (me) navigator.serviceWorker.register(new URL("sw.js", me)).catch(function () {});
  }

  // Light/dark toggle, remembered in this browser.
  var btn = document.getElementById("theme");
  function isDark() {
    return root.dataset.theme ? root.dataset.theme === "dark"
      : matchMedia("(prefers-color-scheme: dark)").matches;
  }
  if (btn) btn.addEventListener("click", function () {
    var next = isDark() ? "light" : "dark";
    root.dataset.theme = next;
    localStorage.setItem("tcv-theme", next);
    if (document.querySelector("pre.mermaid")) location.reload();  // redraw diagrams in the new colours
  });

  // Header menu: Print, and close on outside click, Escape or when focus leaves it.
  var menu = document.querySelector("details.menu");
  if (menu) {
    var summary = menu.querySelector("summary");
    document.getElementById("print").addEventListener("click", function () { menu.open = false; print(); });
    document.addEventListener("click", function (e) { if (!menu.contains(e.target)) menu.open = false; });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && menu.open) { menu.open = false; summary.focus(); }
    });
    menu.addEventListener("focusout", function (e) {
      if (e.relatedTarget && !menu.contains(e.relatedTarget)) menu.open = false;
    });
  }

  // Math: pandoc leaves TeX in .math spans; KaTeX typesets it.
  function typeset() {
    if (!window.katex) return setTimeout(typeset, 50);
    document.querySelectorAll(".math").forEach(function (el) {
      try { katex.render(el.textContent, el, { displayMode: el.classList.contains("display"), throwOnError: false }); }
      catch (e) {}
    });
  }
  if (document.querySelector(".math")) typeset();

  // Show or hide every collapsible answer at once.
  var answers = document.querySelectorAll("details.callout");
  var toggle = document.getElementById("answers");
  if (toggle && answers.length) {
    toggle.hidden = false;
    var sync = function () {
      var open = Array.prototype.every.call(answers, function (d) { return d.open; });
      toggle.textContent = open ? "Hide all answers" : "Show all answers";
    };
    toggle.addEventListener("click", function () {
      var open = toggle.textContent.indexOf("Show") === 0;
      answers.forEach(function (d) { d.open = open; });
      sync();
    });
    answers.forEach(function (d) { d.addEventListener("toggle", sync); });
  }

  // "Know for the exam" checklists: tickable, remembered per page in this browser.
  var boxes = document.querySelectorAll("main input[type=checkbox]");
  if (boxes.length) {
    var key = "tcv-checks:" + location.pathname;
    var saved = {};
    try { saved = JSON.parse(localStorage.getItem(key) || "{}"); } catch (e) {}
    boxes.forEach(function (b, i) {
      b.disabled = false;
      if (i in saved) b.checked = saved[i];
      b.addEventListener("change", function () {
        saved[i] = b.checked;
        localStorage.setItem(key, JSON.stringify(saved));
      });
    });
  }

  // Printing opens every answer; closing the dialog restores them.
  var wasOpen = [];
  addEventListener("beforeprint", function () {
    wasOpen = Array.prototype.map.call(answers, function (d) { return d.open; });
    answers.forEach(function (d) { d.open = true; });
  });
  addEventListener("afterprint", function () {
    answers.forEach(function (d, i) { d.open = wasOpen[i]; });
  });

  // Course filter on the home page: hides cards (and empty departments) that don't match.
  var filter = document.getElementById("filter");
  if (filter) filter.addEventListener("input", function () {
    var q = filter.value.trim().toLowerCase(), any = false;
    document.querySelectorAll(".dept").forEach(function (d) {
      var shown = 0;
      d.querySelectorAll(".card").forEach(function (c) {
        var ok = !q || c.dataset.search.indexOf(q) >= 0 || c.textContent.toLowerCase().indexOf(q) >= 0;
        c.hidden = !ok; if (ok) shown++;
      });
      d.hidden = !shown; if (shown) any = true;
    });
    document.getElementById("nomatch").hidden = any;
  });

  // Reading progress bar and the current section highlighted in the contents.
  var bar = document.getElementById("bar");
  var links = {};
  document.querySelectorAll(".toc a").forEach(function (a) { links[a.getAttribute("href").slice(1)] = a; });
  var heads = Array.prototype.filter.call(document.querySelectorAll("main h2[id], main h3[id]"),
                                          function (h) { return links[h.id]; });
  function onScroll() {
    if (bar) {
      var max = document.documentElement.scrollHeight - innerHeight;
      bar.style.width = (max > 0 ? Math.min(100, scrollY / max * 100) : 0) + "%";
    }
    if (heads.length) {
      var cur = heads[0];
      heads.forEach(function (h) { if (h.getBoundingClientRect().top < 120) cur = h; });
      for (var k in links) links[k].classList.toggle("active", k === cur.id);
    }
  }
  if (bar || heads.length) { addEventListener("scroll", onScroll, { passive: true }); onScroll(); }

  // Link icon on headings: click to copy a link to that section.
  document.querySelectorAll("main.guide h2[id], main.guide h3[id]").forEach(function (h) {
    var a = document.createElement("a");
    a.className = "anchor"; a.href = "#" + h.id; a.textContent = "#";
    a.title = "Copy a link to this section"; a.setAttribute("aria-label", a.title);
    a.addEventListener("click", function (e) {
      e.preventDefault();
      var url = location.href.split("#")[0] + "#" + h.id;
      history.replaceState(null, "", "#" + h.id);
      if (navigator.clipboard) navigator.clipboard.writeText(url);
      a.textContent = "✓"; setTimeout(function () { a.textContent = "#"; }, 1200);
    });
    h.appendChild(a);
  });

  // Settings page: theme, text size and font, saved in this browser (the <head> script applies them on every page).
  var form = document.querySelector("main.settings");
  if (form) {
    var ls = localStorage;
    var get = { theme: function () { return ls.getItem("tcv-theme") || ""; },
                size: function () { return ls.getItem("tcv-size") || "1"; },
                serif: function () { return ls.getItem("tcv-serif") === "1" ? "1" : "0"; },
                scheme: function () { return ls.getItem("tcv-scheme") || ""; } };
    var apply = function () {
      var t = get.theme();
      if (t) root.dataset.theme = t; else delete root.dataset.theme;
      if (get.scheme()) root.dataset.scheme = get.scheme(); else delete root.dataset.scheme;
      root.style.setProperty("--text-scale", get.size());
      root.classList.toggle("serif", get.serif() === "1");
      ["theme", "scheme", "size", "serif"].forEach(function (n) {
        form.querySelectorAll("input[name=" + n + "]").forEach(function (r) { r.checked = r.value === get[n](); });
      });
      var n = 0;
      for (var i = 0; i < ls.length; i++) if (ls.key(i).indexOf("tcv-checks:") === 0) n++;
      document.getElementById("checks-count").textContent =
        n ? "Saved for " + n + " guide" + (n === 1 ? "" : "s") + "." : "Nothing saved yet.";
    };
    form.addEventListener("change", function (e) {
      var r = e.target, key = { theme: "tcv-theme", scheme: "tcv-scheme", size: "tcv-size", serif: "tcv-serif" }[r.name];
      if (!key) return;
      if (r.value === "" || (r.name === "size" && r.value === "1") || (r.name === "serif" && r.value === "0")) ls.removeItem(key);
      else ls.setItem(key, r.value);
      apply();
    });
    document.getElementById("clear-checks").addEventListener("click", function () {
      if (!confirm("Clear the ticked checklist items in every guide?")) return;
      Object.keys(ls).forEach(function (k) { if (k.indexOf("tcv-checks:") === 0) ls.removeItem(k); });
      apply();
    });
    document.getElementById("reset-settings").addEventListener("click", function () {
      ["tcv-theme", "tcv-scheme", "tcv-size", "tcv-serif"].forEach(function (k) { ls.removeItem(k); });
      apply();
    });
    apply();
  }

  // Report page: fill in the page being reported, then open a pre-filled GitHub issue.
  var rep = document.getElementById("report");
  if (rep) {
    var params = new URLSearchParams(location.search);
    var pageTitle = params.get("title") || "", pageUrl = params.get("page") || document.referrer || "";
    document.getElementById("r-page").value = pageTitle ? pageTitle + " (" + pageUrl + ")" : pageUrl;
    rep.addEventListener("submit", function (e) {
      e.preventDefault();
      var type = document.getElementById("r-type").value;
      var q = new URLSearchParams({
        template: "report.yml",
        title: "[" + type + "] " + (pageTitle || pageUrl),
        page: document.getElementById("r-page").value,
        description: document.getElementById("r-desc").value
      });
      window.open("https://github.com/covingtown/triton-course-vault/issues/new?" + q.toString(), "_blank", "noopener");
    });
  }

  // Search: the Search page (query from ?q=) and each course page (scoped to that course).
  var pf = document.getElementById("pagefind");
  if (pf && window.PagefindUI) {
    var course = pf.dataset.course;
    var ui = new PagefindUI({
      element: "#pagefind", showSubResults: true, showImages: false, highlightParam: "highlight",
      translations: { placeholder: course ? "Search " + course : "Search every study guide" },
      // Results show the school and term (quarter) after the title.
      processResult: function (r) {
        var m = r.meta || {}, extra = [m.school, m.term].filter(Boolean).join(" · ");
        if (extra) r.meta.title = r.meta.title + " · " + extra;
        return r;
      }
    });
    if (course) {
      // Pagefind resets the selected filters once it has loaded them, so set the course
      // filter again after loading and when the reader starts typing.
      var scope = function () { ui.triggerFilters({ course: [course] }); };
      scope(); setTimeout(scope, 800);
      pf.addEventListener("focusin", scope, { once: true });
    }
    var q = new URLSearchParams(location.search).get("q");
    if (q) ui.triggerSearch(q);
  } else if (pf) {
    pf.innerHTML = '<p class="missing">Search is available on the published site.</p>';
  }
})();
