/* Builds the homework form URL only when a person interacts with a button,
   so the address never appears in the page source for scrapers.
   data-k is base64 of either a forms.gle ID or a full https:// URL. */
(function () {
  function arm(e) {
    var a = e.currentTarget;
    if (a.dataset.k && a.getAttribute('href') === '#') {
      var v = atob(a.dataset.k);
      a.setAttribute('href', v.indexOf('https://') === 0 ? v : 'https://forms.gle/' + v);
    }
  }
  document.querySelectorAll('.homework-btn[data-k]').forEach(function (a) {
    ['pointerdown', 'touchstart', 'focus', 'click'].forEach(function (ev) {
      a.addEventListener(ev, arm, { passive: true });
    });
  });
})();
