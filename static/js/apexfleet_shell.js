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


/* APEXFLEET_UPLOAD_EXPORT_V1_START */
(() => {
  'use strict';
  const moduleMatch = window.location.pathname.match(/^\/module\/([^/]+)(?:\/|$)/);
  const kind = moduleMatch ? moduleMatch[1] : null;
  const importable = new Set(['vehicle', 'driver', 'fuel', 'item', 'inspection']);
  const upload = document.getElementById('hdrUploadBtn') || [...document.querySelectorAll('header a, header button')].find(el => /upload/i.test(el.textContent || ''));
  if (upload) {
    if (kind && importable.has(kind)) {
      upload.href = `/batch-upload/${encodeURIComponent(kind)}/`;
      upload.classList.remove('is-disabled'); upload.removeAttribute('aria-disabled');
      upload.title = `Upload ${kind} records from CSV`;
    } else {
      upload.classList.add('is-disabled'); upload.setAttribute('aria-disabled','true');
      upload.title = 'CSV upload is not available for this page';
      upload.addEventListener('click', e => e.preventDefault());
    }
  }

  const clean = value => String(value ?? '').replace(/\s+/g, ' ').trim();
  function getExportTable() {
    return document.querySelector('#realtimeDataTable') ||
      [...document.querySelectorAll('main table, .main-content table')].find(table => table.querySelector('thead th') && table.querySelector('tbody tr')) || null;
  }
  function getExportData() {
    const table = getExportTable();
    if (!table) return null;
    const headers = [...table.querySelectorAll('thead th')];
    const columns = headers.map((th,index)=>({index,label:clean(th.innerText || th.textContent)}))
      .filter(col => col.label && !/^(actions?|select)$/i.test(col.label));
    const rows = [...table.querySelectorAll('tbody tr')]
      .filter(row => {
        if (row.hidden || row.style.display === 'none') return false;
        if (row.id === 'noFilterMatchRow' || row.classList.contains('empty-db-row')) return false;
        return row.querySelectorAll('td').length > 0;
      })
      .map(row => {
        const cells=[...row.querySelectorAll(':scope > td')];
        return columns.map(col => clean(cells[col.index]?.innerText || cells[col.index]?.textContent));
      })
      .filter(row => row.some(Boolean) && !/^no records/i.test(row.join(' ')));
    return columns.length && rows.length ? {headers:columns.map(c=>c.label),rows} : null;
  }
  function baseName(){
    const title=clean(document.querySelector('.topbar-title, header .topbar-title, h1')?.textContent) || kind || 'records';
    return `ApexFleet_${title.replace(/[^a-z0-9]+/gi,'_').replace(/^_+|_+$/g,'')}_${new Date().toISOString().slice(0,10)}`;
  }
  function save(blob,name){
    const url=URL.createObjectURL(blob), a=document.createElement('a');
    a.href=url; a.download=name; a.style.display='none'; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(()=>URL.revokeObjectURL(url),1500);
  }
  const quoted=v=>`"${String(v).replace(/"/g,'""')}"`;
  function csv(){
    const d=getExportData(); if(!d){ alert('No visible filtered records are available to export.'); return; }
    const text='\uFEFF'+[d.headers,...d.rows].map(r=>r.map(quoted).join(',')).join('\r\n');
    save(new Blob([text],{type:'text/csv;charset=utf-8'}),`${baseName()}.csv`);
  }
  function excel(){
    const d=getExportData(); if(!d){ alert('No visible filtered records are available to export.'); return; }
    const esc=v=>String(v).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
    const head=d.headers.map(v=>`<th>${esc(v)}</th>`).join('');
    const body=d.rows.map(r=>`<tr>${r.map(v=>`<td>${esc(v)}</td>`).join('')}</tr>`).join('');
    const html=`<!doctype html><html><head><meta charset="utf-8"></head><body><table border="1"><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table></body></html>`;
    save(new Blob(['\uFEFF',html],{type:'application/vnd.ms-excel'}),`${baseName()}.xls`);
  }
  function pdf(){
    const d=getExportData(); if(!d){ alert('No visible filtered records are available to export.'); return; }
    const esc=v=>String(v).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
    const w=window.open('','_blank'); if(!w){ alert('Allow pop-ups for ApexFleet to export PDF.'); return; }
    const head=d.headers.map(v=>`<th>${esc(v)}</th>`).join('');
    const body=d.rows.map(r=>`<tr>${r.map(v=>`<td>${esc(v)}</td>`).join('')}</tr>`).join('');
    w.document.open();
    w.document.write(`<!doctype html><html><head><meta charset="utf-8"><title>${esc(baseName())}</title><style>@page{size:landscape;margin:10mm}body{font:10px Arial;color:#172033}h1{font-size:18px}table{width:100%;border-collapse:collapse}th{background:#123254;color:#fff}th,td{border:1px solid #cbd5e1;padding:5px;text-align:left}tr:nth-child(even){background:#f8fafc}</style></head><body><h1>${esc(baseName().replaceAll('_',' '))}</h1><table><thead><tr>${head}</tr></thead><tbody>${body}</tbody></table></body></html>`);
    w.document.close(); w.focus(); setTimeout(()=>w.print(),300);
  }

  const table=getExportTable();
  const headerLeft=document.querySelector('header.topbar .topbar-left, header .topbar-left');
  const oldMenu=document.getElementById('hdrExportMenu');
  if (!table && oldMenu) oldMenu.remove();
  if (table && headerLeft && !oldMenu) {
    const menu=document.createElement('details'); menu.id='hdrExportMenu'; menu.className='hdr-export-menu';
    menu.innerHTML='<summary class="hdr-btn hdr-btn-export" title="Export visible filtered records">Export</summary><div class="hdr-export-options"><button type="button" data-export="excel">Excel</button><button type="button" data-export="csv">CSV</button><button type="button" data-export="pdf">PDF</button></div>';
    headerLeft.appendChild(menu);
    menu.querySelector('[data-export="excel"]').addEventListener('click',()=>{excel();menu.open=false;});
    menu.querySelector('[data-export="csv"]').addEventListener('click',()=>{csv();menu.open=false;});
    menu.querySelector('[data-export="pdf"]').addEventListener('click',()=>{pdf();menu.open=false;});
  }
  document.addEventListener('contextmenu',event=>{
    if(event.target.closest('input,textarea,select,option,a,button,summary,details')) return;
    if(!getExportData()) return;
    event.preventDefault(); excel();
  });
})();
/* APEXFLEET_UPLOAD_EXPORT_V1_END */

