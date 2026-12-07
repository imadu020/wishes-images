/* WishPics — copy-link buttons + the daily "Today's Good Morning image" pick.
   The pick is deterministic: day-of-year modulo the good-morning list, so
   every visitor sees the same image on the same day and it changes daily. */
(function () {
  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var url = btn.getAttribute("data-copy");
      var note = document.querySelector("[data-copy-note]");
      function done() { if (note) note.textContent = "Link copied — paste it anywhere to share this image."; }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(done, function () { window.prompt("Copy this link:", url); });
      } else { window.prompt("Copy this link:", url); }
    });
  });

  var box = document.querySelector("[data-today]");
  if (box) {
    try {
      var slugs = JSON.parse(box.getAttribute("data-slugs"));
      var now = new Date();
      var start = new Date(now.getFullYear(), 0, 0);
      var doy = Math.floor((now - start) / 86400000);
      var slug = slugs[doy % slugs.length];
      var img = box.querySelector("img");
      var view = box.querySelectorAll('a[href*="/good-morning/"]');
      if (img && slug) {
        img.src = "/assets/img/good-morning/" + slug + "-sm.jpg";
        view.forEach(function (a) {
          if (a.classList.contains("img-link") || a.textContent.trim() === "View") {
            a.href = "/good-morning/" + slug + "/";
          }
        });
        var dl = box.querySelector('a[download]');
        if (dl) dl.href = "/assets/img/good-morning/" + slug + ".jpg";
      }
    } catch (e) { /* build-time pick stays */ }
  }
})();
