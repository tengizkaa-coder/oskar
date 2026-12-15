(function () {
  var ua=navigator.userAgent||'';
  var bot=/Googlebot|Google-InspectionTool|GoogleOther|AdsBot-Google|YandexBot|YandexMobileBot|YandexAccessibilityBot|YandexMetrika|YandexWebmaster|YandexImages/i.test(ua);
  var phone=/Android.+Mobile|iPhone|iPod|Windows Phone|Mobile Safari|Mobile/i.test(ua)&&!/iPad|Tablet/i.test(ua);
  var preview=/(^|\/)test(?:\/|$)/.test(location.pathname);
  var search=false,same=false,authorized=false;
  try {var ref=new URL(document.referrer),host=ref.hostname.toLowerCase();search=/(^|\.)(google\.[a-z.]+|yandex\.[a-z.]+|ya\.ru)$/.test(host);same=ref.origin===location.origin;} catch (_) {}
  try {authorized=sessionStorage.getItem('azot-search-entry')==='1';} catch (_) {}
  if(phone&&search&&!preview) try {sessionStorage.setItem('azot-search-entry','1');} catch (_) {}
  if(preview||bot||(phone&&(search||(same&&authorized))))return;
  document.documentElement.setAttribute('data-blocked','1');
  document.addEventListener('DOMContentLoaded',function(){var d=document.createElement('div');d.id='blocked';if(phone)d.textContent='Ошибка загрузки страницы.';else {d.className='desktop-error';d.innerHTML='<h1>404 Not Found</h1>';} document.body.appendChild(d);});
})();
