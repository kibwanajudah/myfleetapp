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

  function currentModuleUrls() {
    const path = window.location.pathname;
    let match = path.match(/^\/module\/([^/]+)(?:\/([^/]+))?/);
    if (match) {
      const kind = match[1];
      const pk = match[2] && match[2] !== 'new' ? match[2] : null;
      return { create: `/module/${kind}/new/`, remove: pk ? `/module/${kind}/${pk}/delete/` : null };
    }
    match = path.match(/^\/(procurement|workshop)\/records\/([^/]+)(?:\/([^/]+))?/);
    if (match) {
      const prefix = match[1];
      const kind = match[2];
      return { create: `/${prefix}/records/${kind}/new/`, remove: null };
    }
    return { create: null, remove: null };
  }
  const moduleUrls = currentModuleUrls();
  const newButton = document.getElementById('hdrNewBtn');
  if (newButton) {
    if (moduleUrls.create) newButton.href = moduleUrls.create;
    else {
      newButton.classList.add('is-disabled');
      newButton.setAttribute('aria-disabled', 'true');
      newButton.addEventListener('click', event => event.preventDefault());
    }
  }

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
    // The global Save action becomes available immediately when a data form opens.
    save.disabled = false;
    save.classList.remove('is-disabled');
    save.classList.add('is-active');
    save.addEventListener('click', () => form.requestSubmit ? form.requestSubmit() : form.submit());
    form.addEventListener('submit', () => { save.disabled = true; save.textContent = 'Saving...'; });
  }

  if (del && main) {
    const link = main.querySelector('a[href*="/delete/"]');
    const deleteUrl = link?.href || moduleUrls.remove;
    if (deleteUrl) {
      // Delete opens the protected confirmation page. It never performs a GET deletion.
      del.href = deleteUrl;
      del.classList.remove('is-disabled');
      del.classList.add('is-active');
      del.removeAttribute('aria-disabled');
    } else {
      del.addEventListener('click', event => event.preventDefault());
    }
  }

  document.querySelectorAll('details.nav-group').forEach(group => {
    group.addEventListener('toggle', () => {
      if (group.open) document.querySelectorAll('details.nav-group[open]').forEach(other => { if (other !== group) other.open = false; });
    });
  });
})();

// Fleet list multi-selection controls. Kept in the external shell bundle so it
// works under the production Content-Security-Policy, which blocks inline JS.
(() => {
  'use strict';
  const form = document.getElementById('bulkDeleteForm');
  const headerDelete = document.getElementById('hdrDeleteBtn');
  if (!form || !headerDelete) return;

  const selector = '.record-selector[name="selected_records"]';
  const all = document.getElementById('selectAllRecords');
  const count = document.getElementById('selectionCount');
  const boxes = () => [...form.querySelectorAll(selector)];
  const visibleBoxes = () => boxes().filter(box => box.closest('tr')?.offsetParent !== null);

  function refreshHeaderDelete() {
    const selected = boxes().filter(box => box.checked);
    const active = selected.length > 0;
    if (count) count.textContent = `${selected.length} selected`;
    if (all) {
      const visible = visibleBoxes();
      all.checked = visible.length > 0 && visible.every(box => box.checked);
      all.indeterminate = visible.some(box => box.checked) && !all.checked;
    }
    headerDelete.classList.toggle('is-active', active);
    headerDelete.classList.toggle('is-disabled', !active);
    headerDelete.setAttribute('aria-disabled', active ? 'false' : 'true');
    headerDelete.setAttribute('tabindex', active ? '0' : '-1');
    headerDelete.title = active
      ? `Delete ${selected.length} selected record${selected.length === 1 ? '' : 's'}`
      : 'Select a record to delete';
  }

  document.addEventListener('change', event => {
    if (event.target.matches(selector)) refreshHeaderDelete();
    if (all && event.target === all) {
      visibleBoxes().forEach(box => { box.checked = all.checked; });
      refreshHeaderDelete();
    }
  });

  headerDelete.addEventListener('click', event => {
    const selected = boxes().filter(box => box.checked);
    if (!selected.length) {
      event.preventDefault();
      return;
    }
    event.preventDefault();
    const noun = selected.length === 1 ? 'record' : 'records';
    if (window.confirm(`Delete ${selected.length} selected ${noun}? Linked records will block the operation. This cannot be undone.`)) {
      form.requestSubmit ? form.requestSubmit() : form.submit();
    }
  }, true);

  refreshHeaderDelete();
})();
