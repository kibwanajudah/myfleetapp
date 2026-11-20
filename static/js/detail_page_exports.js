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
    popup.document.write(`<!doctype html><html><head><meta charset="utf-8"><title>${htmlEscape(safeName())}</title><style>
@page{size:A4 landscape;margin:8mm}
*{box-sizing:border-box}
html,body{width:100%;margin:0;padding:0;background:#fff;color:#172033;font:9px/1.25 Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.print-report,.print-sheet,.document-sheet,.detail-page,.detail-container{width:100%!important;max-width:none!important;margin:0!important;padding:0!important;border:0!important;box-shadow:none!important}
.doc-letterhead{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(210px,32%);align-items:start;gap:12px;border-bottom:1.5px solid #123254;padding:0 0 8px;margin:0 0 9px}
.doc-app-name{font-size:18px!important;line-height:1.05;font-weight:800}.doc-org-name{font-size:9px}.doc-subtitle{font-size:8px;letter-spacing:.02em}.doc-org-name,.doc-subtitle,.doc-timestamp{color:#64748b}.doc-meta-box{text-align:right!important;font-size:8px;overflow-wrap:anywhere}
.doc-section-title{font-size:9px!important;font-weight:800;text-transform:uppercase;background:#eef3f8!important;border-left:3px solid #2563eb;padding:6px 8px!important;margin:9px 0 5px!important;break-after:avoid-page}
.detail-grid{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;column-gap:18px!important;row-gap:0!important;width:100%!important}
.detail-item{min-width:0;border-bottom:1px solid #dbe3ee;padding:4px 0!important;break-inside:avoid-page}.detail-label{display:block;color:#64748b;font-size:7px!important;line-height:1.1;font-weight:800;text-transform:uppercase}.detail-value{display:block;margin-top:2px;font-size:9px!important;font-weight:700;overflow-wrap:anywhere;word-break:break-word}
table{width:100%!important;max-width:100%!important;table-layout:fixed!important;border-collapse:collapse;margin:0 0 8px;font-size:7.5px;break-inside:auto}thead{display:table-header-group}tfoot{display:table-footer-group}tr{break-inside:avoid-page}th,td{border:1px solid #b9c7d8;padding:3px 4px!important;text-align:left;vertical-align:top;white-space:normal!important;overflow-wrap:anywhere!important;word-break:normal!important}th{background:#123254!important;color:#fff!important;font-weight:700}th:first-child,td:first-child{width:4%}th:nth-last-child(2),td:nth-last-child(2){width:12%}th:last-child,td:last-child{width:21%}
.doc-signatures{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:18px;break-inside:avoid-page}.sig-line{border-bottom:1px solid #172033;min-height:18px}.sig-caption{font-size:7px}.tag{font-size:7px!important;padding:2px 4px!important}
a{color:inherit;text-decoration:none}.no-print,button,.button,script{display:none!important}
@media print{body{zoom:.96}.detail-item,.doc-section-title,.doc-letterhead,.doc-signatures{break-inside:avoid-page}}
</style></head><body>${clone.outerHTML}<script>window.addEventListener('load',()=>setTimeout(()=>window.print(),350));<\/script></body></html>`);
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
