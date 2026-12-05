// Registers the small service worker so pages can be read offline. Nothing is sent anywhere.
(function () {
  if (!('serviceWorker' in navigator)) return;
  var me = document.currentScript && document.currentScript.src;
  if (!me) return;
  var swUrl = me.replace(/js\/register-sw\.js(\?.*)?$/, 'sw.js');
  window.addEventListener('load', function () {
    navigator.serviceWorker.register(swUrl).catch(function () { /* offline reading just won't be available */ });
  });
})();
