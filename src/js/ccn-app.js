/* ===== CCN installable app: Install and Update buttons (ccn-hoshino-and-colleagues, common/app-delivery.md, 7) =====
   © Computational Classnotes · CC BY-NC-SA 4.0
   ccnApp({ cachePrefix, build, what, What, title, installNote, busyText, busy, say }) wires #ccn-install and #ccn-update. */
function ccnApp(o) {
  const $ = (s, el = document) => el.querySelector(s), say = o.say, busy = o.busy || (() => false), CACHE_PREFIX = o.cachePrefix;
  if (/[?&]reinstall=/.test(location.search)) { history.replaceState(null, "", location.pathname + location.hash); setTimeout(() => say("Updated to build " + o.build + "."), 300); }
  async function ccnReinstall() {
    if (location.protocol === "file:") return say("Updating needs the page's web address.");
    if (busy()) return say(o.busyText);
    say("Updating…");
    try { const r = await fetch(location.pathname + "?u=" + Date.now(), { cache: "no-store" }); if (!r.ok) throw 0; }
    catch (e) { return say("No connection: " + o.what + " was not changed. Try again online."); }
    const base = location.origin + location.pathname.replace(/[^/]*$/, "");
    const own = [...new Set(performance.getEntriesByType("resource").map(e => e.name).filter(u => u.startsWith(base)))];
    try { for (const k of await caches.keys()) if (k.startsWith(CACHE_PREFIX)) await caches.delete(k); } catch (e) {}
    if (o.sw !== false) try { const reg = await (navigator.serviceWorker && navigator.serviceWorker.getRegistration()); if (reg) await reg.unregister(); } catch (e) {}   /* a page without its own worker leaves the site's alone */
    await Promise.all(own.concat(o.sw === false ? [] : [base + "manifest.webmanifest", base + "sw.js"]).map(u => fetch(u, { cache: "reload" }).catch(() => {})));
    location.replace(location.pathname + "?reinstall=" + Date.now() + location.hash);
  }
  $("#ccn-update").onclick = ccnReinstall;
  /* a new release found by itself: offered, never applied without a click */
  const offer = () => { const b = $("#ccn-update"); b.textContent = "Update now"; b.classList.add("new"); say("A new release of " + o.what + " is ready."); };
  if (o.sw === false) {   /* no service worker: compare the build in the page's ccn-build meta tag with the one on the server */
    const check = () => fetch(location.pathname + "?u=" + Date.now(), { cache: "no-store" }).then(r => r.ok ? r.text() : "").then(txt => {
      const m = txt.match(/<meta name="ccn-build" content="([^"]+)"/); if (m && m[1] !== o.build) offer(); }).catch(() => {});
    if (location.protocol !== "file:") { setTimeout(check, 4000); document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") check(); }); setInterval(check, 30 * 60 * 1000); }
  }
  if (o.sw !== false && "serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost")) {
    navigator.serviceWorker.register("sw.js", { updateViaCache: "none" }).then(reg => {
      const watch = w => w && w.addEventListener("statechange", () => { if (w.state === "installed" && navigator.serviceWorker.controller) offer(); });
      if (reg.waiting && navigator.serviceWorker.controller) offer();
      reg.addEventListener("updatefound", () => watch(reg.installing));
      const check = () => reg.update().catch(() => {});
      document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible") check(); });
      setInterval(check, 30 * 60 * 1000);
    }).catch(() => {});
  }
  /* install: the browser's own prompt where it offers one, otherwise the steps for this device */
  let deferred = null;
  const standalone = () => matchMedia("(display-mode: standalone)").matches || matchMedia("(display-mode: window-controls-overlay)").matches || navigator.standalone === true;
  const instB = $("#ccn-install");
  if (!instB) return;   /* a page that is not installed has Update only */
  const markInstalled = () => { instB.textContent = "Installed"; instB.disabled = true; instB.title = o.What + " is installed on this device"; };
  if (standalone()) markInstalled();
  window.addEventListener("beforeinstallprompt", e => { e.preventDefault(); deferred = e; });
  window.addEventListener("appinstalled", () => { deferred = null; markInstalled(); say("Installed: " + o.what + " now has its own icon and window."); });
  function installHelp() {
    const old = $(".install-help"); if (old) { old.remove(); return; }
    const ua = navigator.userAgent, ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1), mac = /Macintosh/.test(ua) && !ios, android = /Android/.test(ua), safari = /Safari/.test(ua) && !/Chrome|CriOS|Edg|Android/.test(ua);
    const step = ios ? "Tap <b>Share</b> (the square with the arrow), then <b>Add to Home Screen</b>, then <b>Add</b>."
      : android ? "Open the browser's menu <b>⋮</b> and choose <b>Install app</b> (on some phones, <b>Add to Home screen</b>)."
      : mac && safari ? "Choose <b>File → Add to Dock</b>."
      : "Click the install icon at the right of the address bar, or open the menu <b>⋮</b> → <b>Cast, save and share</b> → <b>Install page as app</b>. Firefox on a computer does not install web apps: open the page in Chrome, Edge or Safari.";
    const d = document.createElement("div"); d.className = "install-help"; d.setAttribute("role", "dialog"); d.setAttribute("aria-label", "Install " + o.title);
    d.innerHTML = `<b>Install ${o.title}</b><p>${step}</p><p class="muted" style="font-size:.84rem">${o.installNote}</p><button class="btn" type="button">Close</button>`;
    $("button", d).onclick = () => d.remove(); document.body.appendChild(d);
  }
  instB.onclick = async () => {
    if (standalone()) return say(o.What + " is already installed.");
    if (location.protocol === "file:") return say("Installing needs the page's web address.");
    if (deferred) { deferred.prompt(); const r = await deferred.userChoice.catch(() => null); deferred = null; if (r && r.outcome === "dismissed") say("Not installed. Press Install again whenever you like."); return; }
    installHelp();
  };

}
