(() => {
  'use strict';
  const body = document.body;
  const nav = document.getElementById('nav');
  const toggle = document.getElementById('sidebarToggle');
  const save = document.getElementById('hdrSaveBtn');
  const del = document.getElementById('hdrDeleteBtn');
  const main = document.querySelector('main.main-content');
  const postForms = [...document.querySelectorAll('main form[method="post"], main form[method="POST"]')]
    .filter(form => !form.action.includes('/logout') && !form.closest('.org-dropdown-menu'));
  const form = postForms[0] || null;

  function setCollapsed(collapsed) {
    body.classList.toggle('sidebar-collapsed', collapsed);
    if (nav) nav.setAttribute('aria-hidden', collapsed ? 'true' : 'false');
    if (toggle) {
      toggle.textContent = collapsed ? '»' : '«';
      toggle.setAttribute('aria-expanded', String(!collapsed));
    }
    try { localStorage.setItem('af_nav_collapsed', collapsed ? '1' : '0'); } catch (_) {}
  }
  let collapsed = false;
  try { collapsed = localStorage.getItem('af_nav_collapsed') === '1'; } catch (_) {}
  setCollapsed(collapsed);
  toggle?.addEventListener('click', () => setCollapsed(!body.classList.contains('sidebar-collapsed')));

  if (form && save) {
    const controls = [...form.elements].filter(el => el.name && !['hidden','submit','button'].includes(el.type));
    const refresh = () => {
      const populated = controls.some(el => el.type === 'checkbox' ? el.checked : String(el.value || '').trim());
      save.disabled = !populated;
      save.classList.toggle('is-active', populated);
    };
    controls.forEach(el => { el.addEventListener('input', refresh); el.addEventListener('change', refresh); });
    save.addEventListener('click', () => form.requestSubmit ? form.requestSubmit() : form.submit());
    form.addEventListener('submit', () => { save.disabled = true; save.textContent = 'Saving...'; });
    refresh();
  }

  if (del && main) {
    const link = main.querySelector('a[href*="/delete/"]');
    if (link) {
      del.href = link.href;
      del.classList.remove('is-disabled');
      del.classList.add('is-active');
      del.removeAttribute('aria-disabled');
    }
  }

  document.querySelectorAll('details.nav-group').forEach(group => {
    group.addEventListener('toggle', () => {
      if (group.open) document.querySelectorAll('details.nav-group[open]').forEach(other => { if (other !== group) other.open = false; });
    });
  });
})();
