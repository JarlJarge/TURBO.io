// Menu behaviour for the guide. No libraries, no network requests.
// Without JavaScript the page still works: every section opens by hand.
(function () {
  "use strict";

  var panels = Array.prototype.slice.call(document.querySelectorAll("details.panel"));
  var links = Array.prototype.slice.call(document.querySelectorAll("#sidebar a[data-target]"));
  var menuBtn = document.getElementById("menu-btn");
  var expandBtn = document.getElementById("expand-btn");
  var openAll = false;

  function markActive(id) {
    links.forEach(function (a) {
      var on = a.dataset.target === id;
      a.classList.toggle("active", on);
      if (on) { a.setAttribute("aria-current", "true"); } else { a.removeAttribute("aria-current"); }
    });
  }

  function closeMenu() {
    document.body.classList.remove("menu-open");
    menuBtn.setAttribute("aria-expanded", "false");
  }

  var outline = document.getElementById("outline");

  // List the open section's sub-headings (shown on wide screens only).
  function fillOutline(panel) {
    var list = outline.querySelector("ol");
    list.textContent = "";
    Array.prototype.forEach.call(panel.querySelectorAll("h3[id]"), function (h) {
      var li = document.createElement("li");
      var a = document.createElement("a");
      a.href = "#" + h.id;
      a.textContent = h.textContent;
      li.appendChild(a);
      list.appendChild(li);
    });
    outline.hidden = list.children.length === 0;
  }

  // Open one section and fold the rest away. The id may be a section or a sub-heading inside one.
  function show(id, scroll) {
    var el = document.getElementById(id);
    var target = el && el.closest("details.panel");
    if (!target) { return; }
    if (!openAll) {
      panels.forEach(function (p) { p.open = (p === target); });
    } else {
      target.open = true;
    }
    markActive(target.id);
    fillOutline(target);
    closeMenu();
    if (scroll) { el.scrollIntoView({ block: "start" }); }
  }

  links.forEach(function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      history.replaceState(null, "", "#" + a.dataset.target);
      show(a.dataset.target, true);
    });
  });

  // Opening a section by its own title bar folds the others too.
  panels.forEach(function (p) {
    p.addEventListener("toggle", function () {
      if (!p.open) { return; }
      markActive(p.id);
      fillOutline(p);
      if (!openAll) {
        panels.forEach(function (other) { if (other !== p) { other.open = false; } });
      }
    });
  });

  expandBtn.addEventListener("click", function () {
    openAll = !openAll;
    expandBtn.setAttribute("aria-pressed", String(openAll));
    expandBtn.textContent = openAll ? "One section at a time" : "Open all sections";
    if (openAll) {
      panels.forEach(function (p) { p.open = true; });
    } else {
      var current = document.querySelector("#sidebar a.active");
      show(current ? current.dataset.target : "start", true);
    }
  });

  menuBtn.addEventListener("click", function () {
    var open = document.body.classList.toggle("menu-open");
    menuBtn.setAttribute("aria-expanded", String(open));
  });

  // A Copy button on every command block.
  Array.prototype.forEach.call(document.querySelectorAll("pre"), function (pre) {
    if (!navigator.clipboard) { return; }
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "copy";
    btn.textContent = "Copy";
    btn.addEventListener("click", function () {
      navigator.clipboard.writeText(pre.querySelector("code").textContent).then(function () {
        btn.textContent = "Copied";
        setTimeout(function () { btn.textContent = "Copy"; }, 1500);
      });
    });
    pre.appendChild(btn);
  });

  window.addEventListener("hashchange", function () { show(location.hash.slice(1), true); });
  show(location.hash.slice(1) || "start", Boolean(location.hash));
})();
