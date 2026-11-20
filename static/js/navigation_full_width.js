(() => {
  'use strict';
  const body = document.body;
  const nav = document.getElementById('nav');
  const toggle = document.getElementById('sidebarToggle');
  if (!body || !nav || !toggle) return;

  function isCollapsed() {
    return body.classList.contains('sidebar-collapsed') ||
      document.documentElement.classList.contains('sidebar-collapsed') ||
      body.classList.contains('nav-collapsed') ||
      document.documentElement.classList.contains('nav-collapsed');
  }

  function synchronize() {
    const collapsed = isCollapsed() || nav.hidden || getComputedStyle(nav).display === 'none';
    body.classList.toggle('sidebar-collapsed', collapsed);
    document.documentElement.classList.toggle('sidebar-collapsed', collapsed);
    nav.setAttribute('aria-hidden', collapsed ? 'true' : 'false');
    toggle.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
    toggle.setAttribute('aria-label', collapsed ? 'Show navigation pane' : 'Hide navigation pane');
    toggle.title = collapsed ? 'Show navigation pane' : 'Hide navigation pane';
    requestAnimationFrame(() => window.dispatchEvent(new Event('resize')));
  }

  toggle.addEventListener('click', () => {
    // Run after the existing ApexFleet toggle handler has changed its state.
    requestAnimationFrame(synchronize);
  });

  new MutationObserver(synchronize).observe(body, { attributes: true, attributeFilter: ['class'] });
  new MutationObserver(synchronize).observe(nav, { attributes: true, attributeFilter: ['class', 'style', 'hidden'] });
  window.addEventListener('pageshow', synchronize);
  synchronize();
})();
