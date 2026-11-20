(() => {
  'use strict';
  const nav = document.getElementById('nav');
  const toggle = document.getElementById('sidebarToggle');
  if (!nav || !toggle) return;
  const root = document.documentElement;
  const body = document.body;
  const storageKey = 'af_nav_collapsed';

  function apply(collapsed) {
    body.classList.toggle('sidebar-collapsed', collapsed);
    root.classList.toggle('sidebar-collapsed', collapsed);
    body.classList.remove('nav-collapsed');
    root.classList.remove('nav-collapsed');
    nav.hidden = collapsed;
    nav.setAttribute('aria-hidden', String(collapsed));
    toggle.textContent = collapsed ? '»' : '«';
    toggle.setAttribute('aria-expanded', String(!collapsed));
    toggle.setAttribute('aria-label', collapsed ? 'Show navigation pane' : 'Hide navigation pane');
    toggle.title = collapsed ? 'Show navigation pane' : 'Hide navigation pane';
    try { localStorage.setItem(storageKey, collapsed ? '1' : '0'); } catch (_) {}
    requestAnimationFrame(() => window.dispatchEvent(new Event('resize')));
  }

  // Capture phase prevents older competing handlers from immediately restoring
  // the previous state. This handler becomes the single source of truth.
  toggle.addEventListener('click', event => {
    event.preventDefault();
    event.stopImmediatePropagation();
    apply(!body.classList.contains('sidebar-collapsed'));
  }, true);

  let collapsed = false;
  try { collapsed = localStorage.getItem(storageKey) === '1'; } catch (_) {}
  apply(collapsed);
})();
