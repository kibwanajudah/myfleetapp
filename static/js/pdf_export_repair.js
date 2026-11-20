(() => {
  'use strict';
  const report = document.querySelector('main.main-content .print-report, main.main-content .print-sheet');
  if (!report) return;

  function printCompleteReport() {
    document.body.classList.add('af-exporting-pdf');
    document.querySelectorAll('main.main-content details').forEach(details => {
      details.dataset.afWasOpen = details.open ? '1' : '0';
      details.open = true;
    });
    requestAnimationFrame(() => requestAnimationFrame(() => window.print()));
  }

  window.addEventListener('afterprint', () => {
    document.body.classList.remove('af-exporting-pdf');
    document.querySelectorAll('main.main-content details[data-af-was-open]').forEach(details => {
      details.open = details.dataset.afWasOpen === '1';
      delete details.dataset.afWasOpen;
    });
  });

  function attach() {
    const menu = document.getElementById('hdrExportMenu');
    if (!menu) return false;
    const pdf = menu.querySelector('[data-detail-export="pdf"], [data-export="pdf"]');
    if (!pdf || pdf.dataset.afPdfRepair === '1') return Boolean(pdf);
    pdf.dataset.afPdfRepair = '1';
    pdf.addEventListener('click', event => {
      event.preventDefault();
      event.stopImmediatePropagation();
      menu.open = false;
      printCompleteReport();
    }, true);
    return true;
  }

  if (!attach()) {
    const observer = new MutationObserver(() => { if (attach()) observer.disconnect(); });
    observer.observe(document.body, { childList: true, subtree: true });
  }
})();
