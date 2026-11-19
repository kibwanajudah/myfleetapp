const menu = document.getElementById('menu');
const nav = document.getElementById('nav');
const navGroups = document.querySelectorAll('aside details.nav-group');


// Highlight active link and parent category based on current URL path
const currentPath = window.location.pathname;
document.querySelectorAll('aside a[href]').forEach((link) => {
  const href = link.getAttribute('href');
  if (href === currentPath || (href !== '/' && currentPath.startsWith(href))) {
    link.classList.add('active');
    const parentGroup = link.closest('details.nav-group');
    if (parentGroup) parentGroup.classList.add('has-active');
  }
});

// Single open flyout + desktop hover + click toggle
navGroups.forEach((group) => {
  group.addEventListener('toggle', () => {
    if (group.open) {
      navGroups.forEach((other) => {
        if (other !== group) other.removeAttribute('open');
      });
    }
  });

  // Hover auto-open disabled to keep strictly one module open at a time

  group.addEventListener('mouseleave', () => {
    if (window.innerWidth > 800) {
      group.removeAttribute('open');
    }
  });
});

document.addEventListener('click', (e) => {
  if (nav && !nav.contains(e.target)) {
    navGroups.forEach((group) => group.removeAttribute('open'));
  }
});

// Elegant UI: accessible mobile navigation and local light/dark preference.
const navScrim = document.getElementById('nav-scrim');
const themeToggle = document.getElementById('theme-toggle');
function setNav(open) {
  if (!nav || !menu) return;
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
  if (navScrim) {
    navScrim.classList.toggle('show', open);
    navScrim.setAttribute('aria-hidden', String(!open));
  }
}
if (menu && nav) {
  menu.addEventListener('click', () => setNav(!nav.classList.contains('open')));
}
if (navScrim) navScrim.addEventListener('click', () => setNav(false));
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape') setNav(false);
});
// Operations Suite uses one controlled light theme for predictable contrast.
try { localStorage.removeItem('apexfleet-theme'); } catch (e) {}
delete document.documentElement.dataset.theme;
if (themeToggle) {
  themeToggle.textContent = '☼';
  themeToggle.setAttribute('aria-label', 'ApexFleet display settings');
  themeToggle.setAttribute('title', 'ApexFleet display settings');
  themeToggle.addEventListener('click', () => {
    document.documentElement.classList.toggle('high-contrast');
  });
}


// Permission-aware, tenant-scoped live search.
(() => {
  const form = document.querySelector('.live-search');
  if (!form) return;
  const input = form.querySelector('input[type="search"]');
  const panel = form.querySelector('.live-search-results');
  const clear = form.querySelector('.search-clear');
  const endpoint = form.dataset.searchUrl;
  let timer = null;
  let controller = null;
  let activeIndex = -1;

  const escapeHtml = (value) => String(value).replace(/[&<>'"]/g, (ch) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;'
  }[ch]));

  const close = () => {
    panel.hidden = true;
    panel.innerHTML = '';
    activeIndex = -1;
    input.setAttribute('aria-expanded', 'false');
  };

  const setActive = (index) => {
    const items = [...panel.querySelectorAll('[role="option"]')];
    if (!items.length) return;
    activeIndex = (index + items.length) % items.length;
    items.forEach((item, i) => item.classList.toggle('active', i === activeIndex));
    items[activeIndex].scrollIntoView({ block: 'nearest' });
  };

  const render = (data) => {
    const rows = data.results || [];
    if (!rows.length) {
      panel.innerHTML = '<div class="live-search-empty">No matching records</div>';
    } else {
      panel.innerHTML = rows.map((row) => `
        <a role="option" href="${escapeHtml(row.url)}" class="live-search-result">
          <span class="search-result-label">${escapeHtml(row.label)}</span>
          <span class="search-result-meta">${escapeHtml(row.subtitle)}</span>
        </a>`).join('');
    }
    panel.hidden = false;
    input.setAttribute('aria-expanded', 'true');
    activeIndex = -1;
  };

  const search = async () => {
    const query = input.value.trim();
    clear.hidden = !query;
    if (query.length < 2) {
      close();
      return;
    }
    if (controller) controller.abort();
    controller = new AbortController();
    panel.hidden = false;
    panel.innerHTML = '<div class="live-search-loading">Searching…</div>';
    input.setAttribute('aria-expanded', 'true');
    try {
      const response = await fetch(`${endpoint}?q=${encodeURIComponent(query)}`, {
        headers: { 'X-Requested-With': 'XMLHttpRequest' },
        credentials: 'same-origin',
        signal: controller.signal
      });
      if (!response.ok) throw new Error('Search request failed');
      render(await response.json());
    } catch (error) {
      if (error.name !== 'AbortError') {
        panel.innerHTML = '<div class="live-search-empty">Search unavailable</div>';
      }
    }
  };

  input.addEventListener('input', () => {
    window.clearTimeout(timer);
    timer = window.setTimeout(search, 220);
  });
  input.addEventListener('keydown', (event) => {
    if (panel.hidden) return;
    if (event.key === 'ArrowDown') { event.preventDefault(); setActive(activeIndex + 1); }
    else if (event.key === 'ArrowUp') { event.preventDefault(); setActive(activeIndex - 1); }
    else if (event.key === 'Enter' && activeIndex >= 0) {
      event.preventDefault();
      panel.querySelectorAll('[role="option"]')[activeIndex].click();
    } else if (event.key === 'Escape') { close(); input.blur(); }
  });
  clear.addEventListener('click', () => {
    input.value = '';
    clear.hidden = true;
    close();
    input.focus();
  });
  document.addEventListener('click', (event) => {
    if (!form.contains(event.target)) close();
  });
  form.addEventListener('submit', (event) => {
    const first = panel.querySelector('[role="option"]');
    if (!panel.hidden && first) {
      event.preventDefault();
      window.location.assign(first.href);
    }
  });
})();

// Prevent duplicate record creation while preserving HTML5 validation.
(() => {
  document.querySelectorAll('form').forEach((form) => {
    form.addEventListener('submit', () => {
      const selector = form.id ? `button[type="submit"][form="${CSS.escape(form.id)}"], #${CSS.escape(form.id)} button[type="submit"]` : null;
      const buttons = selector ? document.querySelectorAll(selector) : form.querySelectorAll('button[type="submit"]');
      buttons.forEach((button) => {
        button.disabled = true;
        button.setAttribute('aria-disabled', 'true');
        button.dataset.originalText = button.textContent;
        button.textContent = 'Saving…';
      });
    });
  });
})();


/* ApexFleet CSP-safe search and filter wiring v2 */
document.addEventListener('DOMContentLoaded', () => {
  const byId = (id) => document.getElementById(id);

  // Current sidebar global search markup from templates/base.html.
  const input = byId('moduleNavSearch');
  const resultBox = byId('globalLiveResults');
  const clearButton = byId('navSearchClear');
  let searchTimer;
  let searchAbort;
  const escapeHtml2 = (value) => String(value ?? '').replace(/[&<>'"]/g, (ch) => ({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[ch]));
  function closeResults() {
    if (resultBox) { resultBox.style.display='none'; resultBox.innerHTML=''; }
  }
  async function currentGlobalSearch() {
    if (!input) return;
    const raw=input.value.trim();
    const q=raw.toLowerCase();
    if (clearButton) clearButton.style.display=raw ? 'flex' : 'none';
    document.querySelectorAll('#nav details.nav-group').forEach((group) => {
      const title=(group.querySelector('summary')?.textContent || '').toLowerCase();
      let matches=0;
      group.querySelectorAll('.flyout a').forEach((link) => {
        const hit=!q || title.includes(q) || link.textContent.toLowerCase().includes(q);
        link.style.display=hit ? 'flex' : 'none';
        if (hit) matches++;
      });
      group.style.display=matches ? '' : 'none';
    });
    if (!resultBox || raw.length < 2) { closeResults(); return; }
    if (searchAbort) searchAbort.abort();
    searchAbort=new AbortController();
    resultBox.style.display='block';
    resultBox.innerHTML='<div style="padding:10px 12px">Searching...</div>';
    try {
      const endpoint=input.dataset.searchUrl || '/api/live-search/';
      const response=await fetch(endpoint+'?q='+encodeURIComponent(raw),{credentials:'same-origin',headers:{'X-Requested-With':'XMLHttpRequest'},signal:searchAbort.signal});
      if (!response.ok) throw new Error('HTTP '+response.status);
      const data=await response.json();
      const items=data.results || [];
      resultBox.innerHTML=items.length ? items.map((item) => '<a href="'+escapeHtml2(item.url)+'"><span class="res-title">'+escapeHtml2(item.label)+'</span><span class="res-meta">'+escapeHtml2(item.subtitle)+'</span></a>').join('') : '<div style="padding:10px 12px">No matching records found.</div>';
    } catch (error) {
      if (error.name !== 'AbortError') resultBox.innerHTML='<div style="padding:10px 12px;color:#b91c1c">Search unavailable</div>';
    }
  }
  if (input) input.addEventListener('input', () => { clearTimeout(searchTimer); searchTimer=setTimeout(currentGlobalSearch,220); });
  if (clearButton && input) clearButton.addEventListener('click', () => { input.value=''; currentGlobalSearch(); input.focus(); });

  // Core module table search, status filter and sort.
  const body=byId('realtimeTableBody');
  if (body) {
    const search=byId('realtimeTableSearch'), status=byId('realtimeStatusFilter'), sort=byId('realtimeSortSelect');
    const reset=byId('realtimeResetBtn'), count=byId('liveRowCount'), noMatch=byId('noFilterMatchRow');
    const form=byId('realtimeFilterForm');
    if (form) form.addEventListener('submit',(e)=>e.preventDefault());
    const apply=()=>{
      const q=(search?.value||'').trim().toLowerCase(), st=(status?.value||'').toLowerCase(), order=sort?.value||'-created_at';
      const rows=[...body.querySelectorAll('tr[data-label]')];
      rows.sort((a,b)=> order==='created_at' ? +(a.dataset.created||0)- +(b.dataset.created||0) : order==='-updated_at' ? +(b.dataset.updated||0)- +(a.dataset.updated||0) : order==='alpha_asc' ? (a.dataset.label||'').localeCompare(b.dataset.label||'') : order==='alpha_desc' ? (b.dataset.label||'').localeCompare(a.dataset.label||'') : +(b.dataset.created||0)- +(a.dataset.created||0));
      let shown=0;
      rows.forEach((row)=>{ body.appendChild(row); const hit=(!q || row.textContent.toLowerCase().includes(q)) && (!st || (row.dataset.status||'').toLowerCase()===st); row.style.display=hit?'':'none'; if(hit) shown++; });
      if(noMatch){body.appendChild(noMatch);noMatch.style.display=rows.length&&shown===0?'':'none';}
      if(count) count.textContent=shown+' record(s) found';
      if(reset) reset.style.display=(q||st||order!=='-created_at')?'inline-flex':'none';
    };
    search?.addEventListener('input',apply); status?.addEventListener('change',apply); sort?.addEventListener('change',apply);
    reset?.addEventListener('click',()=>{if(search)search.value='';if(status)status.value='';if(sort)sort.value='-created_at';apply();});
  }

  // Release 3 and Release 4 list search/sort.
  const relBody=byId('relLiveBody');
  if (relBody) {
    const search=byId('relLiveSearch'), sort=byId('relLiveSort'), count=byId('relLiveCount');
    const apply=()=>{const q=(search?.value||'').trim().toLowerCase(), order=sort?.value||'-created';const rows=[...relBody.querySelectorAll('tr[data-label]')];rows.sort((a,b)=>order==='created'?+(a.dataset.created||0)- +(b.dataset.created||0):order==='alpha_asc'?(a.dataset.label||'').localeCompare(b.dataset.label||''):order==='alpha_desc'?(b.dataset.label||'').localeCompare(a.dataset.label||''):+(b.dataset.created||0)- +(a.dataset.created||0));let shown=0;rows.forEach((row)=>{relBody.appendChild(row);const hit=!q||row.textContent.toLowerCase().includes(q);row.style.display=hit?'':'none';if(hit)shown++;});if(count)count.textContent=shown+' record(s) found';};
    search?.addEventListener('input',apply); sort?.addEventListener('change',apply);
  }
});


/* ApexFleet similar-page CSP handlers v3 */
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('[data-action="print"]').forEach((b)=>b.addEventListener('click',()=>window.print()));
  document.querySelectorAll('[data-action="submit-on-change"]').forEach((el)=>el.addEventListener('change',()=>el.form?.requestSubmit()));

  const add=document.getElementById('addCustomCheckRowBtn');
  const body=document.getElementById('checklistBody');
  if(add && body) add.addEventListener('click',()=>{
    const tr=document.createElement('tr'); tr.style.background='#fffbeb';
    tr.innerHTML='<td>'+(body.rows.length+1)+'</td><td><input type="text" name="custom_label[]" placeholder="Enter custom inspection check item..." required></td><td><select name="custom_severity[]"><option value="Minor">Minor</option><option value="Major" selected>Major</option><option value="Critical">Critical</option></select></td><td><select name="custom_result[]"><option value="Pass" selected>Pass</option><option value="Fail">Fail</option><option value="NA">N/A</option></select></td><td style="display:flex;gap:6px"><input type="text" name="custom_comment[]" placeholder="Comment if Fail..."><button type="button" class="button secondary" data-remove-custom-row="1">&times;</button></td>';
    body.appendChild(tr);
  });
  document.addEventListener('click',(e)=>{const b=e.target.closest('[data-remove-custom-row]');if(b)b.closest('tr')?.remove();});

  const adminSearch=document.getElementById('adminIndexSearch');
  if(adminSearch){
    document.querySelectorAll('#content-main .module').forEach((mod)=>{
      const caption=mod.querySelector('caption, h2'), table=mod.querySelector('table');
      if(!caption||!table||mod.querySelector('details.admin-module-dropdown'))return;
      const details=document.createElement('details');details.className='admin-module-dropdown';
      const summary=document.createElement('summary');summary.textContent=caption.textContent.trim();caption.remove();
      details.append(summary,table);mod.appendChild(details);
    });
    adminSearch.addEventListener('input',()=>{const q=adminSearch.value.trim().toLowerCase();document.querySelectorAll('#content-main .module').forEach((mod)=>{let visible=0;mod.querySelectorAll('tbody tr').forEach((row)=>{const hit=!q||row.textContent.toLowerCase().includes(q);row.style.display=hit?'':'none';if(hit)visible++;});mod.style.display=visible?'':'none';const d=mod.querySelector('details');if(d)d.open=Boolean(q&&visible);});});
  }
});


/* ApexFleet navigation pane toggle and text-action enforcement v4 */
document.addEventListener('DOMContentLoaded', () => {
  const root=document.documentElement;
  const toggle=document.getElementById('navPaneToggle');
  const nav=document.getElementById('nav') || document.querySelector('.sidebar, .nav-rail, aside');
  const storageKey='apexfleet.navigation.collapsed';
  const setState=(collapsed, persist=true)=>{
    root.classList.toggle('nav-pane-collapsed',collapsed);
    document.body.classList.toggle('nav-pane-collapsed',collapsed);
    if(nav){nav.classList.toggle('is-collapsed',collapsed);nav.setAttribute('aria-hidden',collapsed?'true':'false');}
    if(toggle){
      toggle.textContent=collapsed?'»':'«';
      toggle.setAttribute('aria-expanded',collapsed?'false':'true');
      toggle.setAttribute('aria-label',collapsed?'Maximize navigation':'Minimize navigation');
      toggle.title=collapsed?'Maximize navigation':'Minimize navigation';
    }
    if(persist){try{localStorage.setItem(storageKey,collapsed?'1':'0');}catch(_){}}
  };
  let collapsed=false;
  try{collapsed=localStorage.getItem(storageKey)==='1';}catch(_){}
  setState(collapsed,false);
  toggle?.addEventListener('click',(event)=>{event.preventDefault();setState(!document.body.classList.contains('nav-pane-collapsed'));});

  // Make visible page actions descriptive and uppercase. Navigation arrows are the only icon exception.
  const actionSelector='main a.button, main button, .content a.button, .content button, .heading-actions a, .heading-actions button, .action-group a, .action-group button';
  document.querySelectorAll(actionSelector).forEach((el)=>{
    if(el.id==='navPaneToggle')return;
    const visible=(el.textContent||'').replace(/\s+/g,' ').trim();
    const accessible=el.getAttribute('aria-label')||el.getAttribute('title')||'';
    if(!visible && accessible)el.textContent=accessible;
    el.classList.add('text-action-control');
  });
});


/* ApexFleet reliable organization switching v1 */
document.addEventListener('submit',(event)=>{
  const form=event.target;
  if(!(form instanceof HTMLFormElement))return;
  const submitter=event.submitter;
  if(submitter && submitter.name && submitter.value){
    let preserved=form.querySelector('input[data-preserved-submitter="true"]');
    if(!preserved){
      preserved=document.createElement('input');
      preserved.type='hidden';
      preserved.dataset.preservedSubmitter='true';
      form.appendChild(preserved);
    }
    preserved.name=submitter.name;
    preserved.value=submitter.value;
  }
  if(form.matches('[data-no-submit-lock="true"]')){
    form.querySelectorAll('button[type="submit"]').forEach((button)=>{
      button.disabled=false;
      button.removeAttribute('aria-disabled');
    });
  }
},true);
