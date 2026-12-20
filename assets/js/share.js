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
      var picks = JSON.parse(box.getAttribute("data-slugs"));
      var now = new Date();
      var start = new Date(now.getFullYear(), 0, 0);
      var doy = Math.floor((now - start) / 86400000);
      var pick = picks[doy % picks.length];
      if (pick && pick.slug) {
        var slug = pick.slug;
        var page = "/good-morning/" + slug + "/";
        var thumb = "/assets/img/good-morning/" + slug + "-sm.jpg";
        var img = box.querySelector("img");
        if (img) { img.src = thumb; if (pick.alt) img.alt = pick.alt; }
        var cap = box.querySelector("figcaption");
        if (cap && pick.title) cap.textContent = pick.title;
        box.querySelectorAll('a[href*="/good-morning/"]').forEach(function (a) {
          if (a.classList.contains("img-link") || a.textContent.trim() === "View") {
            a.href = page;
          }
        });
        var wa = box.querySelector("a.wa");
        if (wa && pick.title) {
          wa.href = "https://wa.me/?text=" + encodeURIComponent(
            pick.title + " — download & share free: https://wishes-images.pages.dev" + page);
        }
        box.querySelectorAll("[data-slug]").forEach(function (el) {
          el.setAttribute("data-slug", slug);
          el.setAttribute("data-cat", "good-morning");
          if (pick.title) el.setAttribute("data-title", pick.title);
          el.setAttribute("data-thumb", thumb);
          el.setAttribute("data-page", page);
        });
        var dl = box.querySelector("a[download]");
        if (dl) dl.href = "/assets/img/good-morning/" + slug + ".jpg";
      }
    } catch (e) { /* build-time pick stays */ }
  }
})();
