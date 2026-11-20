(() => {
  'use strict';
  const report = document.querySelector('main.main-content .print-report, main.main-content .print-sheet, main.main-content');
  if (!report) return;

  const text = node => String(node?.innerText || node?.textContent || '').replace(/\s+/g, ' ').trim();
  const safeName = () => {
    const ref = text(report.querySelector('.doc-ref')) || text(document.querySelector('.topbar-title')) || 'Record_Details';
    return `ApexFleet_${ref.replace(/[^a-z0-9]+/gi, '_').replace(/^_+|_+$/g, '')}_${new Date().toISOString().slice(0, 10)}`;
  };
  const csvCell = value => `"${String(value ?? '').replace(/"/g, '""')}"`;
  const htmlEscape = value => String(value ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const download = (blob, fileName) => {
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement('a');
    anchor.href = url;
    anchor.download = fileName;
    anchor.style.display = 'none';
    document.body.appendChild(anchor);
    anchor.click();
    anchor.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1500);
  };

  function collectReport() {
    const title = text(report.querySelector('.doc-subtitle')) || text(document.querySelector('.topbar-title')) || 'Record details';
    const organization = text(report.querySelector('.doc-org-name'));
    const reference = text(report.querySelector('.doc-ref'));
    const metadata = [...report.querySelectorAll('.doc-timestamp, .doc-meta-box p, .record-meta')].map(text).filter(Boolean);
    const sections = [];
    let current = { title: 'Record Summary & Specifications', rows: [] };
    sections.push(current);

    const nodes = [...report.querySelectorAll('.doc-section-title, .detail-item, dl, table, .doc-signatures, .status-tracker, .timeline, .checklist-results')];
    const consumed = new Set();
    nodes.forEach(node => {
      if (consumed.has(node) || node.closest('.no-print')) return;
      if (node.matches('.doc-section-title')) {
        current = { title: text(node) || 'Additional information', rows: [] };
        sections.push(current);
        return;
      }
      if (node.matches('.detail-item')) {
        current.rows.push([text(node.querySelector('.detail-label')) || 'Field', text(node.querySelector('.detail-value')) || '—']);
        consumed.add(node);
        return;
      }
      if (node.matches('dl')) {
        const terms = [...node.querySelectorAll(':scope > dt')];
        terms.forEach(term => current.rows.push([text(term), text(term.nextElementSibling) || '—']));
        consumed.add(node);
        return;
      }
      if (node.matches('table')) {
        const heading = node.previousElementSibling?.matches('.doc-section-title, h2, h3') ? text(node.previousElementSibling) : current.title;
        const headers = [...node.querySelectorAll('thead th')].map(text);
        const rows = [...node.querySelectorAll('tbody tr')].map(row => [...row.querySelectorAll(':scope > th, :scope > td')].map(text));
        const tableSection = { title: heading || 'Additional information', headers, rows };
        sections.push(tableSection);
        consumed.add(node);
        return;
      }
      if (node.matches('.doc-signatures')) {
        const signatureRows = [...node.querySelectorAll('.sig-col')].map(col => [text(col.querySelector('.sig-caption')) || 'Approval', text(col)]);
        sections.push({ title: 'Approvals and Sign-off', rows: signatureRows });
        consumed.add(node);
        return;
      }
      const value = text(node);
      if (value) current.rows.push(['Information', value]);
      consumed.add(node);
    });

    const meaningful = sections.filter(section => (section.rows && section.rows.length) || (section.headers && section.headers.length));
    return { title, organization, reference, metadata, sections: meaningful };
  }

  function exportCsv() {
    const data = collectReport();
    const rows = [['ApexFleet Complete Record Export'], ['Report', data.title], ['Organization', data.organization], ['Reference', data.reference], ...data.metadata.map(value => ['Metadata', value])];
    data.sections.forEach(section => {
      rows.push([], [section.title]);
      if (section.headers?.length) rows.push(section.headers);
      rows.push(...(section.rows || []));
    });
    const content = '\uFEFF' + rows.map(row => row.map(csvCell).join(',')).join('\r\n');
    download(new Blob([content], { type: 'text/csv;charset=utf-8' }), `${safeName()}.csv`);
  }

  function exportExcel() {
    const data = collectReport();
    const sections = data.sections.map(section => {
      const head = section.headers?.length ? `<thead><tr>${section.headers.map(v => `<th>${htmlEscape(v)}</th>`).join('')}</tr></thead>` : '';
      const body = (section.rows || []).map(row => `<tr>${row.map((v, i) => i === 0 && row.length === 2 ? `<th>${htmlEscape(v)}</th>` : `<td>${htmlEscape(v)}</td>`).join('')}</tr>`).join('');
      return `<h2>${htmlEscape(section.title)}</h2><table>${head}<tbody>${body}</tbody></table>`;
    }).join('');
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>body{font-family:Arial,sans-serif;color:#172033}h1,h2{color:#123254}h2{margin-top:22px}table{border-collapse:collapse;width:100%;margin-bottom:16px}th,td{border:1px solid #b9c5d3;padding:7px;text-align:left;vertical-align:top}th{background:#123254;color:#fff}.meta{margin-bottom:14px;color:#526174}</style></head><body><h1>${htmlEscape(data.title)}</h1><div class="meta"><b>Organization:</b> ${htmlEscape(data.organization)}<br><b>Reference:</b> ${htmlEscape(data.reference)}<br>${data.metadata.map(htmlEscape).join('<br>')}</div>${sections}</body></html>`;
    download(new Blob(['\uFEFF', html], { type: 'application/vnd.ms-excel' }), `${safeName()}.xls`);
  }

  function exportPdf() {
    const clone = report.cloneNode(true);
    clone.querySelectorAll('.no-print, button, .button, script').forEach(node => node.remove());
    clone.querySelectorAll('[hidden], details').forEach(node => { node.hidden = false; if (node.tagName === 'DETAILS') node.open = true; });
    clone.querySelectorAll('*').forEach(node => { node.style.maxHeight = 'none'; node.style.overflow = 'visible'; });
    const popup = window.open('', '_blank');
    if (!popup) {
      alert('Allow pop-ups for ApexFleet, then select PDF again.');
      return;
    }
    popup.document.open();
    popup.document.write(`<!doctype html><html><head><meta charset="utf-8"><title>${htmlEscape(safeName())}</title><style>@page{size:A4 portrait;margin:10mm}*{box-sizing:border-box}body{margin:0;font:11px Arial,sans-serif;color:#172033}.print-sheet{width:100%}.doc-letterhead{display:flex;justify-content:space-between;gap:16px;border-bottom:2px solid #123254;padding-bottom:12px;margin-bottom:16px}.doc-app-name{font-size:22px;font-weight:800}.doc-org-name,.doc-subtitle,.doc-timestamp{color:#64748b}.doc-meta-box{text-align:right}.doc-section-title{font-weight:800;text-transform:uppercase;background:#eef3f8;border-left:4px solid #2563eb;padding:9px 11px;margin:16px 0 10px}.detail-grid{display:grid;grid-template-columns:1fr 1fr;gap:0 24px}.detail-item{border-bottom:1px solid #dbe3ee;padding:8px 0}.detail-label{display:block;color:#64748b;font-size:9px;font-weight:800;text-transform:uppercase}.detail-value{display:block;margin-top:4px;font-weight:700}table{width:100%;border-collapse:collapse;margin-bottom:14px}th,td{border:1px solid #cbd5e1;padding:6px;text-align:left;vertical-align:top}th{background:#123254;color:#fff}.doc-signatures{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:34px}.sig-line{border-bottom:1px solid #172033;min-height:25px}@media print{a{color:inherit;text-decoration:none}.detail-item,table,.doc-section-title{break-inside:avoid}}</style></head><body>${clone.outerHTML}<script>window.addEventListener('load',()=>setTimeout(()=>window.print(),250));<\/script></body></html>`);
    popup.document.close();
  }

  function installMenu() {
    const header = document.querySelector('header.topbar .topbar-left, header .topbar-left');
    if (!header) return;
    document.getElementById('hdrExportMenu')?.remove();
    const menu = document.createElement('details');
    menu.id = 'hdrExportMenu';
    menu.className = 'hdr-export-menu';
    menu.innerHTML = '<summary class="hdr-btn hdr-btn-export" title="Download the complete record">Export</summary><div class="hdr-export-options" role="menu"><button type="button" data-detail-export="excel">Excel</button><button type="button" data-detail-export="csv">CSV</button><button type="button" data-detail-export="pdf">PDF</button></div>';
    header.appendChild(menu);
    const actions = { excel: exportExcel, csv: exportCsv, pdf: exportPdf };
    menu.querySelectorAll('[data-detail-export]').forEach(button => button.addEventListener('click', event => {
      event.preventDefault();
      actions[button.dataset.detailExport]();
      menu.open = false;
    }));
  }

  installMenu();
})();
