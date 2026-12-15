/* BURAQ Smart Attendance — shell behaviour. No dependencies. */
(function () {
  "use strict";

  var root = document.documentElement;

  function store(key, value) {
    try { localStorage.setItem(key, value); } catch (e) { /* private mode */ }
  }

  /* --- theme ------------------------------------------------------------ */
  document.addEventListener("click", function (event) {
    var toggle = event.target.closest("#themeToggle");
    if (!toggle) return;
    var next = root.dataset.theme === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    store("buraq-theme", next);
    toggle.setAttribute("aria-label", next === "dark" ? "Switch to light theme" : "Switch to dark theme");
  });

  /* --- sidebar rail (desktop) ------------------------------------------- */
  document.addEventListener("click", function (event) {
    if (!event.target.closest("#navToggle")) return;
    var next = root.dataset.nav === "rail" ? "full" : "rail";
    root.dataset.nav = next;
    store("buraq-nav", next);
  });

  /* --- drawer (mobile) -------------------------------------------------- */
  function closeDrawer() { root.removeAttribute("data-drawer"); }

  document.addEventListener("click", function (event) {
    if (event.target.closest("#menuToggle")) {
      if (root.getAttribute("data-drawer") === "open") closeDrawer();
      else root.setAttribute("data-drawer", "open");
      return;
    }
    if (event.target.closest(".scrim")) closeDrawer();
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") closeDrawer();
  });

  /* --- attendance ribbon ------------------------------------------------
     Renders <span class="ribbon" data-days="ppLaP..."> as day marks.
     p = present, l = late, a = absent, v = leave, . = no record.
  --------------------------------------------------------------------- */
  var states = { p: "present", l: "late", a: "absent", v: "leave" };

  document.querySelectorAll(".ribbon[data-days]").forEach(function (node) {
    var days = node.getAttribute("data-days") || "";
    var html = "";
    for (var i = 0; i < days.length; i++) {
      var state = states[days[i]];
      html += state ? '<i data-s="' + state + '"></i>' : "<i></i>";
    }
    node.innerHTML = html;
  });

  /* --- client-side list filter ------------------------------------------
     Any input with data-filter="<selector>" hides non-matching rows.
  --------------------------------------------------------------------- */
  document.querySelectorAll("input[data-filter]").forEach(function (input) {
    input.addEventListener("input", function () {
      var needle = input.value.trim().toLowerCase();
      document.querySelectorAll(input.getAttribute("data-filter")).forEach(function (row) {
        var hay = (row.getAttribute("data-search") || row.textContent || "").toLowerCase();
        row.style.display = !needle || hay.indexOf(needle) !== -1 ? "" : "none";
      });
    });
  });

  /* --- smooth navigation -------------------------------------------------
     A thin bar at the top shows the next page is on its way, and a submit
     button shows a spinner instead of looking frozen. Purely visual: links
     and forms behave exactly as before. Downloads, new tabs and in-page
     anchors are left alone so nothing gets stuck.
  --------------------------------------------------------------------- */
  var bar = document.createElement("div");
  bar.className = "nav-progress";
  bar.setAttribute("aria-hidden", "true");
  document.body.appendChild(bar);
  var resetTimer = null;

  function startProgress() {
    bar.classList.remove("is-on");
    void bar.offsetWidth;
    bar.classList.add("is-on");
    clearTimeout(resetTimer);
    resetTimer = setTimeout(stopProgress, 9000);
  }

  function stopProgress() {
    bar.classList.remove("is-on");
    document.querySelectorAll(".btn.is-busy").forEach(function (b) { b.classList.remove("is-busy"); });
  }

  var fileLike = /\.(csv|xlsx|xls|pdf|zip|buraq|json)(\?|$)|\/(export|backup|full-backup|payroll-backup|payslip)/i;

  document.addEventListener("click", function (event) {
    if (event.defaultPrevented || event.button !== 0) return;
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    var link = event.target.closest("a[href]");
    if (!link || link.id === "menuToggle2") return;
    var href = link.getAttribute("href") || "";
    if (!href || href.charAt(0) === "#" || /^(mailto|tel|javascript):/i.test(href)) return;
    if (link.target && link.target !== "_self") return;
    if (link.hasAttribute("download") || fileLike.test(href)) return;
    if (link.origin && link.origin !== location.origin) return;
    closeDrawer();
    startProgress();
  });

  document.addEventListener("submit", function (event) {
    var form = event.target;
    // Let any confirm() or validation handlers run first.
    setTimeout(function () {
      if (event.defaultPrevented) return;
      if (form.target && form.target !== "_self") return;
      if (fileLike.test(form.getAttribute("action") || "")) return;
      startProgress();
      var btn = event.submitter || form.querySelector("button[type=submit], .btn[type=submit]");
      if (btn && btn.classList && btn.classList.contains("btn")) btn.classList.add("is-busy");
    }, 0);
  });

  // Coming back with the browser Back button restores the page as it was.
  window.addEventListener("pageshow", stopProgress);
})();
