/* WishPics — Name Card Maker. Runs 100% in the browser: the chosen picture
   is drawn on a canvas, the greeting + name are lettered over it, and the
   result downloads or shares as a PNG. Nothing is uploaded anywhere.
   Occasions (23 Dec 2026): good morning, birthday, Merry Christmas, good
   night, thank you, congratulations, Eid, Diwali, get well soon — deep-link
   with ?occasion=<category-slug>. Sizes: WhatsApp Status tall or square. */
(function () {
  var canvas = document.getElementById("nc-canvas");
  if (!canvas) return;
  var ctx = canvas.getContext("2d");
  var nameInput = document.getElementById("nc-name");
  var greetSel = document.getElementById("nc-greeting");
  var occSel = document.getElementById("nc-occasion");
  var sizeSel = document.getElementById("nc-size");
  var note = document.querySelector("[data-nc-note]");
  var tpls = Array.prototype.slice.call(document.querySelectorAll("[data-tpl]"));
  var current = new Image();
  var loaded = false;
  var STATE_KEY = "wpNameCardV1";
  function saveState() {
    try {
      var sel = document.querySelector("[data-tpl].sel");
      localStorage.setItem(STATE_KEY, JSON.stringify({
        name: nameInput.value, greeting: greetSel.value,
        occasion: occSel ? occSel.value : "",
        size: sizeSel ? sizeSel.value : "status",
        tpl: sel ? sel.getAttribute("data-tpl") : ""
      }));
    } catch (e) { /* private mode: no persistence, tool still works */ }
  }
  function readState() {
    try { return JSON.parse(localStorage.getItem(STATE_KEY) || "null"); } catch (e) { return null; }
  }
  function pick(btn) {
    tpls.forEach(function (b) { b.classList.remove("sel"); });
    btn.classList.add("sel");
    loaded = false;
    current = new Image();
    current.onload = function () { loaded = true; draw(); };
    current.src = btn.getAttribute("data-tpl");
    saveState();
  }
  function setOccasion(occ, keepGreeting) {
    if (occSel) occSel.value = occ;
    tpls.forEach(function (b) { b.hidden = b.getAttribute("data-occ") !== occ; });
    if (!keepGreeting) {
      var first = greetSel.querySelector('option[data-occ="' + occ + '"]');
      if (first) greetSel.value = first.value;
    }
    var vis = tpls.filter(function (b) { return !b.hidden; });
    var sel = document.querySelector("[data-tpl].sel");
    if (vis.length && (!sel || sel.hidden)) pick(vis[0]); else draw();
    saveState();
  }
  function applySize() {
    canvas.width = 1120;
    canvas.height = (sizeSel && sizeSel.value === "square") ? 1120 : 2240;
    draw(); saveState();
  }
  function fitFont(text, size) {
    ctx.font = "700 " + size + "px Georgia, 'Times New Roman', serif";
    var w = ctx.measureText(text).width, max = canvas.width - 120;
    if (w > max) {
      size = Math.max(40, Math.floor(size * max / w));
      ctx.font = "700 " + size + "px Georgia, 'Times New Roman', serif";
    }
  }
  function draw() {
    var W = canvas.width, H = canvas.height, u = H / 2240;
    ctx.fillStyle = "#FF8F00"; ctx.fillRect(0, 0, W, H);
    if (loaded) {
      var s = Math.max(W / current.width, H / current.height);
      var w = current.width * s, h = current.height * s;
      ctx.drawImage(current, (W - w) / 2, (H - h) / 2, w, h);
    }
    var grad = ctx.createLinearGradient(0, H - 620 * u, 0, H);
    grad.addColorStop(0, "rgba(43,26,8,0)");
    grad.addColorStop(1, "rgba(43,26,8,0.72)");
    ctx.fillStyle = grad; ctx.fillRect(0, H - 620 * u, W, 620 * u);
    ctx.textAlign = "center";
    ctx.shadowColor = "rgba(0,0,0,0.45)"; ctx.shadowBlur = 18; ctx.shadowOffsetY = 4;
    ctx.fillStyle = "#ffffff";
    fitFont(greetSel.value, 118);
    ctx.fillText(greetSel.value, W / 2, H - 330 * u - 90);
    var name = (nameInput.value || "Your Name").trim() || "Your Name";
    ctx.fillStyle = "#FFCC80";
    fitFont(name, 96);
    ctx.fillText(name, W / 2, H - 180 * u - 50);
    ctx.shadowColor = "transparent";
    ctx.font = "400 40px Arial, sans-serif";
    ctx.fillStyle = "rgba(255,255,255,0.85)";
    ctx.fillText("Made free at WishPics", W / 2, H - 84 * u - 16);
  }
  tpls.forEach(function (b) { b.addEventListener("click", function () { pick(b); }); });
  nameInput.addEventListener("input", function () { draw(); saveState(); });
  greetSel.addEventListener("change", function () { draw(); saveState(); });
  if (occSel) occSel.addEventListener("change", function () { setOccasion(occSel.value, false); });
  if (sizeSel) sizeSel.addEventListener("change", applySize);
  var saved = readState();
  if (saved) {
    if (saved.name) nameInput.value = saved.name;
    if (saved.size && sizeSel) sizeSel.value = saved.size;
  }
  var wanted = "";
  try { wanted = new URLSearchParams(location.search).get("occasion") || ""; } catch (e) {}
  var startOcc = "good-morning";
  if (occSel) {
    var valid = Array.prototype.some.call(occSel.options, function (o) { return o.value === wanted; });
    if (valid) startOcc = wanted;
    else if (saved && saved.occasion) startOcc = saved.occasion;
  }
  if (saved && saved.greeting && !wanted) {
    Array.prototype.forEach.call(greetSel.options, function (o) {
      if (o.value === saved.greeting || o.text === saved.greeting) greetSel.value = o.value;
    });
  }
  canvas.height = (sizeSel && sizeSel.value === "square") ? 1120 : 2240;
  setOccasion(startOcc, !wanted && !!(saved && saved.greeting));
  if (saved && saved.tpl && !wanted) {
    tpls.forEach(function (b) {
      if (b.getAttribute("data-tpl") === saved.tpl && !b.hidden) pick(b);
    });
  }
  function fileName() {
    return "wishpics-" + (occSel ? occSel.value : "wishes") + "-name-card.png";
  }
  document.getElementById("nc-download").addEventListener("click", function () {
    var a = document.createElement("a");
    a.download = fileName();
    a.href = canvas.toDataURL("image/png");
    a.click();
  });
  var shareBtn = document.getElementById("nc-share");
  if (shareBtn) shareBtn.addEventListener("click", function () {
    if (!canvas.toBlob) { document.getElementById("nc-download").click(); return; }
    canvas.toBlob(function (blob) {
      var file = null;
      try { file = new File([blob], fileName(), { type: "image/png" }); } catch (e) {}
      if (file && navigator.canShare && navigator.canShare({ files: [file] }) && navigator.share) {
        navigator.share({ files: [file], title: greetSel.value }).catch(function () {});
      } else {
        document.getElementById("nc-download").click();
        if (note) note.textContent = "Sharing is not available in this browser, so the card was downloaded instead — attach it in WhatsApp.";
      }
    }, "image/png");
  });
})();
