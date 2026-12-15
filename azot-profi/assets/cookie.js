(function () {
  var banner = document.getElementById('cookie-notice');
  var button = document.getElementById('cookie-ok');
  if (!banner || !button) return;
  try { if (localStorage.getItem('azot-notice-dismissed') === '1') return; } catch (_) {}
  banner.hidden = false;
  button.addEventListener('click', function () {
    try { localStorage.setItem('azot-notice-dismissed', '1'); } catch (_) {}
    banner.hidden = true;
  });
})();
