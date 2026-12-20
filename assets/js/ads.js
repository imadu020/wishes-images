/* WishPics — ad loader. 20 Dec 2026 ads order: exactly ONE Native
   slot per content page, near the images/result. Privacy, about and
   404 pages carry no slot and do not load this file.
   This site has NO Adsterra key yet (one of the missing-key sites):
   the slot stays empty and removes itself until this site's OWN
   Native key is created in Imad's Adsterra account and pasted below.
   Never paste another site's key here. */
window.ADS_CONFIG = {
  slots: {
    "native": "<script async data-cfasync=\"false\" src=\"https://bauval.org/21/17be5e8bb2b0fa834bfd75588a2af8d9\"></script><div id=\"container-17be5e8bb2b0fa834bfd75588a2af8d9\"></div>",
    /* PASTE_NATIVE_KEY: when this site's own Adsterra Native Banner
       unit exists, uncomment and replace PASTE_NATIVE_KEY (both
       places) and HOST with the values from its invoke code:
    "native": "<script async data-cfasync=\"false\" src=\"https://HOST/21/PASTE_NATIVE_KEY/invoke.js\"></script><div id=\"container-PASTE_NATIVE_KEY\"></div>"
    */
  }
};

/* Loader: the label appears only when an ad actually fills; a slot
   with no key removes itself at once (no blank box), and a slot whose
   ad never fills removes itself after 20s. */
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function run() {
    var el = document.querySelector('.ad-slot[data-slot="native"]');
    if (!el) return;
    var code = cfg.slots.native;
    if (!code) { el.remove(); return; }
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    label.style.display = "none";
    var body = document.createElement("div");
    body.className = "ad-body";
    body.innerHTML = code;
    el.appendChild(label);
    el.appendChild(body);
    var tries = 0;
    var t = setInterval(function () {
      tries++;
      var filled = false;
      el.querySelectorAll("iframe").forEach(function (f) {
        if (f.offsetHeight > 0) filled = true;
      });
      if (!filled) {
        el.querySelectorAll("[id^='container-']").forEach(function (c) {
          if (c.childElementCount > 0 && c.offsetHeight > 0) filled = true;
        });
      }
      if (filled) {
        el.classList.add("filled");
        label.style.display = "";
        clearInterval(t);
      } else if (tries >= 40) { /* 20s */
        clearInterval(t);
        el.remove();
      }
    }, 500);
    Array.prototype.slice.call(body.querySelectorAll("script")).forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      if (old.textContent) s.textContent = old.textContent;
      old.replaceWith(s);
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
