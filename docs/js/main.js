// Theme switcher
(function () {
  const button = document.getElementById('themeToggle');
  if (!button) return;

  const saved = localStorage.getItem('portfolio-theme');
  const systemDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
  const initial = saved === 'light' || saved === 'dark' ? saved : (systemDark ? 'dark' : 'light');

  function apply(theme, persist) {
    document.documentElement.setAttribute('data-theme', theme);
    const dark = theme === 'dark';
    button.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
    button.setAttribute('aria-pressed', dark ? 'true' : 'false');
    if (persist) localStorage.setItem('portfolio-theme', theme);
  }

  apply(initial, false);
  button.addEventListener('click', function () {
    const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    apply(next, true);
  });
})();

// CV menu
(function () {
  const button = document.getElementById('cvBtn');
  const menu = document.getElementById('cvDropdown');
  if (!button || !menu) return;

  function close(returnFocus) {
    menu.hidden = true;
    button.setAttribute('aria-expanded', 'false');
    if (returnFocus) button.focus();
  }

  button.addEventListener('click', function () {
    const opening = menu.hidden;
    menu.hidden = !opening;
    button.setAttribute('aria-expanded', opening ? 'true' : 'false');
  });

  document.addEventListener('click', function (event) {
    if (!button.contains(event.target) && !menu.contains(event.target)) close(false);
  });

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && !menu.hidden) close(true);
  });

  menu.addEventListener('click', function (event) {
    if (event.target.closest('a')) close(false);
  });
})();

// Mobile navigation
(function () {
  const button = document.getElementById('navToggle');
  const links = document.getElementById('navLinks');
  if (!button || !links) return;

  function close(returnFocus) {
    links.classList.remove('open');
    document.body.classList.remove('nav-open');
    button.setAttribute('aria-expanded', 'false');
    if (returnFocus) button.focus();
  }

  button.addEventListener('click', function () {
    const open = links.classList.toggle('open');
    document.body.classList.toggle('nav-open', open);
    button.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  links.addEventListener('click', function (event) {
    if (event.target.closest('a')) close(false);
  });

  document.addEventListener('click', function (event) {
    if (!button.contains(event.target) && !links.contains(event.target)) close(false);
  });

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && links.classList.contains('open')) close(true);
  });
})();

// Active section marker
(function () {
  const links = [...document.querySelectorAll('.nav-links a[href^="#"]')];
  const sections = links
    .map(link => document.querySelector(link.getAttribute('href')))
    .filter(Boolean);

  if (!('IntersectionObserver' in window) || !sections.length) return;

  const observer = new IntersectionObserver(function (entries) {
    const visible = entries
      .filter(entry => entry.isIntersecting)
      .sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
    if (!visible) return;

    links.forEach(function (link) {
      const active = link.getAttribute('href') === '#' + visible.target.id;
      link.classList.toggle('active', active);
      if (active) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
  }, { rootMargin: '-18% 0px -68%', threshold: [0.05, 0.25, 0.5] });

  sections.forEach(section => observer.observe(section));
})();

// Scroll reveal without replaying when content comes back into view
(function () {
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduced || !('IntersectionObserver' in window)) return;

  const items = document.querySelectorAll('.section-heading, .system-flow article, .career-row, .expertise-grid article, .featured-project, .project-card, .learning-list article');
  items.forEach(item => item.classList.add('reveal'));

  const observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });

  items.forEach(item => observer.observe(item));
})();
