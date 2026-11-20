(() => {
  'use strict';
  const report = document.querySelector('main.main-content .print-report, main.main-content .print-sheet');
  if (!report) return;

  let originalTitle = document.title;
  function preparePrint() {
    originalTitle = document.title;
    document.title = '';
    document.body.classList.add('af-clean-pdf-export');
    document.querySelectorAll('main.main-content details').forEach(details => {
      details.dataset.afWasOpen = details.open ? '1' : '0';
      details.open = true;
    });
  }
  function restorePrint() {
    document.title = originalTitle;
    document.body.classList.remove('af-clean-pdf-export');
    document.querySelectorAll('main.main-content details[data-af-was-open]').forEach(details => {
      details.open = details.dataset.afWasOpen === '1';
      delete details.dataset.afWasOpen;
    });
  }
  function printReport() {
    preparePrint();
    requestAnimationFrame(() => requestAnimationFrame(() => window.print()));
  }
  window.addEventListener('afterprint', restorePrint);

  function attach() {
    const menu = document.getElementById('hdrExportMenu');
    const pdf = menu?.querySelector('[data-detail-export="pdf"], [data-export="pdf"]');
    if (!pdf || pdf.dataset.afCleanPdf === '1') return Boolean(pdf);
    pdf.dataset.afCleanPdf = '1';
    pdf.addEventListener('click', event => {
      event.preventDefault();
      event.stopImmediatePropagation();
      menu.open = false;
      printReport();
    }, true);
    return true;
  }
  if (!attach()) {
    const observer = new MutationObserver(() => { if (attach()) observer.disconnect(); });
    observer.observe(document.body, {subtree:true, childList:true});
  }
})();
