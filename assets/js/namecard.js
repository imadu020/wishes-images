/* WishPics — Name Card Maker. Runs 100% in the browser: the chosen picture
   is drawn on a canvas, the greeting + name are lettered over it, and the
   result downloads as a PNG. Nothing is uploaded anywhere. */
(function () {
  var canvas = document.getElementById("nc-canvas");
  if (!canvas) return;
  var ctx = canvas.getContext("2d");
  var W = canvas.width, H = canvas.height;
  var nameInput = document.getElementById("nc-name");
  var greetSel = document.getElementById("nc-greeting");
  var tpls = Array.prototype.slice.call(document.querySelectorAll("[data-tpl]"));
  var current = new Image();
  var loaded = false;

  /* State persistence — device only (localStorage): the last picture,
     greeting and name are restored on the next visit. Nothing is uploaded. */
  var STATE_KEY = "wpNameCardV1";
  function saveState() {
    try {
      var sel = document.querySelector("[data-tpl].sel");
      localStorage.setItem(STATE_KEY, JSON.stringify({
        name: nameInput.value, greeting: greetSel.value,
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

  function fitFont(text, size) {
    ctx.font = "700 " + size + "px Georgia, 'Times New Roman', serif";
    var w = ctx.measureText(text).width, max = W - 120;
    if (w > max) {
      size = Math.max(40, Math.floor(size * max / w));
      ctx.font = "700 " + size + "px Georgia, 'Times New Roman', serif";
    }
  }

  function draw() {
    ctx.fillStyle = "#FF8F00";
    ctx.fillRect(0, 0, W, H);
    if (loaded) {
      var s = Math.max(W / current.width, H / current.height);
      var w = current.width * s, h = current.height * s;
      ctx.drawImage(current, (W - w) / 2, (H - h) / 2, w, h);
    }
    // soft dark band at the bottom for the name
    var grad = ctx.createLinearGradient(0, H - 620, 0, H);
    grad.addColorStop(0, "rgba(43,26,8,0)");
    grad.addColorStop(1, "rgba(43,26,8,0.72)");
    ctx.fillStyle = grad;
    ctx.fillRect(0, H - 620, W, 620);
    // greeting at the bottom
    ctx.textAlign = "center";
    ctx.shadowColor = "rgba(0,0,0,0.45)";
    ctx.shadowBlur = 18;
    ctx.shadowOffsetY = 4;
    ctx.fillStyle = "#ffffff";
    fitFont(greetSel.value, 118);
    ctx.fillText(greetSel.value, W / 2, H - 330);
    // the name, in the brand colour
    var name = (nameInput.value || "Your Name").trim() || "Your Name";
    ctx.fillStyle = "#FFCC80";
    fitFont(name, 96);
    ctx.fillText(name, W / 2, H - 180);
    ctx.shadowColor = "transparent";
    ctx.font = "400 40px Arial, sans-serif";
    ctx.fillStyle = "rgba(255,255,255,0.85)";
    ctx.fillText("Made free at WishPics", W / 2, H - 84);
  }

  tpls.forEach(function (b) { b.addEventListener("click", function () { pick(b); }); });
  nameInput.addEventListener("input", function () { draw(); saveState(); });
  greetSel.addEventListener("change", function () { draw(); saveState(); });
  var saved = readState();
  if (saved) {
    if (saved.name) nameInput.value = saved.name;
    if (saved.greeting) {
      Array.prototype.forEach.call(greetSel.options, function (o) {
        if (o.text === saved.greeting || o.value === saved.greeting) greetSel.value = o.value || o.text;
      });
    }
  }
  var startTpl = tpls[0];
  if (saved && saved.tpl) {
    tpls.forEach(function (b) { if (b.getAttribute("data-tpl") === saved.tpl) startTpl = b; });
  }
  if (tpls.length) pick(startTpl);

  document.getElementById("nc-download").addEventListener("click", function () {
    var a = document.createElement("a");
    a.download = "wishpics-name-card.png";
    a.href = canvas.toDataURL("image/png");
    a.click();
  });
})();
