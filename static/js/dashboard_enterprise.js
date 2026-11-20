(() => {
  'use strict';
  const root = document.getElementById('afDashboard');
  if (!root) return;
  const filter = document.getElementById('afDashFilter');
  const refresh = document.getElementById('afDashRefresh');
  const theme = document.getElementById('afThemeToggle');
  const last = document.getElementById('afLastRefresh');
  const status = document.getElementById('afLiveStatus');
  const applyFilter = value => {
    root.querySelectorAll('[data-domain]').forEach(el => {
      const domains = (el.dataset.domain || '').split(/\s+/);
      el.hidden = value !== 'all' && !domains.includes(value) && !domains.includes('all');
    });
  };
  filter?.addEventListener('change', () => applyFilter(filter.value));
  root.querySelectorAll('.af-bar-column').forEach(bar => bar.addEventListener('click', () => {
    document.getElementById('afChartDetail').textContent = `${bar.dataset.label}: UGX ${bar.dataset.value} recorded fleet cost.`;
  }));
  const setTheme = dark => {
    root.classList.toggle('af-dark', dark);
    theme.textContent = dark ? 'Light mode' : 'Dark mode';
    theme.setAttribute('aria-pressed', String(dark));
    try { localStorage.setItem('apexfleet.dashboard.dark', dark ? '1' : '0'); } catch (_) {}
  };
  let dark = false;
  try { dark = localStorage.getItem('apexfleet.dashboard.dark') === '1'; } catch (_) {}
  setTheme(dark);
  theme?.addEventListener('click', () => setTheme(!root.classList.contains('af-dark')));
  async function refreshDashboard() {
    if (document.hidden) return;
    root.classList.add('af-loading'); status.textContent = 'Refreshing';
    try {
      const response = await fetch(window.location.href, {headers:{'X-Requested-With':'XMLHttpRequest'}, credentials:'same-origin', cache:'no-store'});
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const html = await response.text();
      const doc = new DOMParser().parseFromString(html, 'text/html');
      const fresh = doc.getElementById('afDashboard');
      if (!fresh) throw new Error('Dashboard payload missing');
      const currentFilter = filter?.value || 'all';
      const currentDark = root.classList.contains('af-dark');
      root.replaceWith(fresh);
      fresh.classList.toggle('af-dark', currentDark);
      window.location.reload();
      applyFilter(currentFilter);
    } catch (error) {
      root.classList.remove('af-loading'); status.textContent = 'Refresh failed';
      console.error('Dashboard refresh failed', error);
    }
  }
  refresh?.addEventListener('click', refreshDashboard);
  const seconds = Math.max(30, Number(root.dataset.refreshSeconds) || 60);
  window.setInterval(refreshDashboard, seconds * 1000);
  window.setInterval(() => {
    if (last) last.textContent = new Date().toLocaleTimeString([], {hour:'2-digit',minute:'2-digit'});
  }, 60000);
})();
