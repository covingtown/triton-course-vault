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

  // Text size and serif, remembered in this browser.
  var size = parseFloat(localStorage.getItem("tcv-size") || "1");
  function applyText() {
    root.style.setProperty("--text-scale", size);
    root.classList.toggle("serif", localStorage.getItem("tcv-serif") === "1");
  }
  applyText();
  function bump(d) { size = Math.min(1.4, Math.max(0.85, Math.round((size + d) * 100) / 100));
                     localStorage.setItem("tcv-size", size); applyText(); }
  var sm = document.getElementById("smaller"), lg = document.getElementById("larger"), sf = document.getElementById("serif");
  if (sm) sm.addEventListener("click", function () { bump(-0.08); });
  if (lg) lg.addEventListener("click", function () { bump(0.08); });
  if (sf) sf.addEventListener("click", function () {
    localStorage.setItem("tcv-serif", localStorage.getItem("tcv-serif") === "1" ? "0" : "1"); applyText();
  });

  // Search (home page only): Pagefind's index is built by the GitHub Action.
  if (document.getElementById("pagefind") && window.PagefindUI) {
    new PagefindUI({ element: "#pagefind", showSubResults: true, showImages: false,
                     translations: { placeholder: "Search every study guide" } });
  } else if (document.getElementById("pagefind")) {
    document.getElementById("pagefind").innerHTML =
      '<p class="missing">Search is available on the published site.</p>';
  }
})();
