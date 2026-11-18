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
