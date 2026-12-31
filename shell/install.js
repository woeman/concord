// Installation is optional; never prompt on page load or alter saves.
// Registration is rooted in Concord rather than the shared Pages origin.
if ('serviceWorker' in navigator && window.isSecureContext) {
  const worker = new URL('../sw.js', import.meta.url);
  navigator.serviceWorker.register(worker, {
    scope: new URL('./', worker).pathname,
    updateViaCache: 'none'
  }).catch(error => console.warn('Concord install support unavailable:', error));
}
