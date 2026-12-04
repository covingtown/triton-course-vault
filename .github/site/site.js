// Site behaviour: theme toggle, math, quiz answer toggle, remembered checklists,
// print layout and search. Loaded at the end of every page.
(function () {
  var root = document.documentElement;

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

  // Search (home page only): Pagefind's index is built by the GitHub Action.
  if (document.getElementById("pagefind") && window.PagefindUI) {
    new PagefindUI({ element: "#pagefind", showSubResults: true, showImages: false,
                     translations: { placeholder: "Search every study guide" } });
  } else if (document.getElementById("pagefind")) {
    document.getElementById("pagefind").innerHTML =
      '<p class="missing">Search is available on the published site.</p>';
  }
})();
