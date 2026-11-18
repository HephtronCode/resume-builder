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
  if (!btn || !dd) return;
  btn.addEventListener("click", function (e) {
    e.stopPropagation();
    const open = dd.hasAttribute("hidden");
    if (open) { dd.removeAttribute("hidden"); btn.setAttribute("aria-expanded", "true"); }
    else { dd.setAttribute("hidden", ""); btn.setAttribute("aria-expanded", "false"); }
  });
  document.addEventListener("click", function () {
    dd.setAttribute("hidden", ""); btn.setAttribute("aria-expanded", "false");
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { dd.setAttribute("hidden", ""); btn.setAttribute("aria-expanded", "false"); }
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

// Scroll reveal
(function () {
  const items = document.querySelectorAll(".t-card, .project-card, .cred-card, .bridge-col, .contact-card");
  items.forEach(function (i) { i.classList.add("reveal"); });
  const io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add("visible"); io.unobserve(en.target); }
    });
  }, { threshold: 0.12 });
  items.forEach(function (i) { io.observe(i); });
})();
