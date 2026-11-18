// Terminal typing effect
(function () {
  const lines = [
    "leading 30+ associates across high-volume fintech operations",
    "building agentic AI workflows for real operational problems",
    "turning ticket data into decisions with SQL, Tableau, Looker"
  ];
  const el = document.getElementById("typed");
  if (!el) return;

  let li = 0, ci = 0, deleting = false;
  function tick() {
    const line = lines[li];
    el.textContent = line.slice(0, ci);
    if (!deleting) {
      if (ci < line.length) { ci++; setTimeout(tick, 34); }
      else { deleting = true; setTimeout(tick, 2200); }
    } else {
      if (ci > 0) { ci--; setTimeout(tick, 12); }
      else { deleting = false; li = (li + 1) % lines.length; setTimeout(tick, 350); }
    }
  }
  tick();
})();

// CV dropdown
(function () {
  const btn = document.getElementById("cvBtn");
  const dd = document.getElementById("cvDropdown");
  const items = dd.querySelectorAll("li");
  if (!btn || !dd) return;
  dd.setAttribute("role", "menu");
  items.forEach(function (i) { i.setAttribute("role", "menuitem"); });
  let focused = -1;

  function openMenu() {
    dd.removeAttribute("hidden");
    btn.setAttribute("aria-expanded", "true");
    focused = 0;
    if (items[focused]) items[focused].focus();
  }
  function closeMenu() {
    dd.setAttribute("hidden", "");
    btn.setAttribute("aria-expanded", "false");
    focused = -1;
  }

  btn.addEventListener("click", function (e) {
    e.stopPropagation();
    if (dd.hasAttribute("hidden")) openMenu(); else closeMenu();
  });

  dd.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { closeMenu(); btn.focus(); }
    else if (e.key === "ArrowDown") {
      e.preventDefault();
      focused = Math.min(focused + 1, items.length - 1);
      if (items[focused]) items[focused].focus();
    }
    else if (e.key === "ArrowUp") {
      e.preventDefault();
      focused = Math.max(focused - 1, 0);
      if (items[focused]) items[focused].focus();
    }
    else if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      if (items[focused]) items[focused].querySelector("a").click();
      closeMenu();
      btn.focus();
    }
  });

  document.addEventListener("click", function (e) {
    if (!btn.contains(e.target) && !dd.contains(e.target)) closeMenu();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !dd.hasAttribute("hidden")) closeMenu();
  });
})();

// Mobile nav
(function () {
  const toggle = document.getElementById("navToggle");
  const links = document.getElementById("navLinks");
  if (!toggle || !links) return;
  toggle.addEventListener("click", function () {
    const open = links.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  });
  links.addEventListener("click", function (e) {
    if (e.target.tagName === "A") links.classList.remove("open");
  });
})();

// Scroll reveal (falls back to visible when JS is off or reduced motion)
(function () {
  const prefersReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const items = document.querySelectorAll(".t-card, .project-card, .cred-card, .bridge-col, .contact-card");
  if (prefersReduced) {
    items.forEach(function (i) { i.style.opacity = "1"; i.style.transform = "none"; });
    return;
  }
  items.forEach(function (i) { i.classList.add("reveal"); });
  const io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add("visible"); io.unobserve(en.target); }
    });
  }, { threshold: 0.12 });
  items.forEach(function (i) { io.observe(i); });
})();
