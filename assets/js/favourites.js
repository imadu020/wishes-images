/* WishPics — "My favourites" + recently-downloaded history.
   Device-only: both lists live in this browser's localStorage. Nothing is
   uploaded, there is no account, and clearing browser data clears them. */
(function () {
  var FAV_KEY = "wpFavsV1", RECENT_KEY = "wpRecentV1", BASE = "https://wishes-images.pages.dev";

  function read(key) {
    try { var v = JSON.parse(localStorage.getItem(key) || "[]"); return Array.isArray(v) ? v : []; }
    catch (e) { return []; }
  }
  function write(key, list) {
    try { localStorage.setItem(key, JSON.stringify(list)); } catch (e) { /* private mode: feature just does not persist */ }
  }
  function itemFrom(el) {
    return {
      slug: el.getAttribute("data-slug") || "",
      cat: el.getAttribute("data-cat") || "",
      title: el.getAttribute("data-title") || "",
      thumb: el.getAttribute("data-thumb") || "",
      page: el.getAttribute("data-page") || "/"
    };
  }
  function isFav(slug) { return read(FAV_KEY).some(function (i) { return i.slug === slug; }); }

  function paintFavButtons() {
    document.querySelectorAll("[data-fav]").forEach(function (btn) {
      var on = isFav(btn.getAttribute("data-slug"));
      btn.textContent = on ? "Saved ✓" : "Save";
      btn.classList.toggle("saved", on);
      btn.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }

  function cardHTML(item, isFavStrip) {
    var wa = "https://wa.me/?text=" + encodeURIComponent(item.title + " — download & share free: " + BASE + item.page);
    var full = item.thumb.replace("-sm.jpg", ".jpg");
    return '<figure class="img-card">' +
      '<a class="img-link" href="' + item.page + '"><img src="' + item.thumb + '" alt="" loading="lazy" width="540" height="1080"></a>' +
      '<figcaption>' + item.title.replace(/</g, "&lt;") + '</figcaption>' +
      '<div class="card-actions">' +
      '<a class="btn small" href="' + full + '" download data-dl data-slug="' + item.slug + '" data-cat="' + item.cat + '" data-title="' + item.title.replace(/"/g, "&quot;") + '" data-thumb="' + item.thumb + '" data-page="' + item.page + '">Download</a>' +
      '<a class="btn small wa" href="' + wa + '" target="_blank" rel="noopener">WhatsApp</a>' +
      (isFavStrip ? '<button type="button" class="btn small ghost fav-btn" data-fav data-slug="' + item.slug + '" data-cat="' + item.cat + '" data-title="' + item.title.replace(/"/g, "&quot;") + '" data-thumb="' + item.thumb + '" data-page="' + item.page + '">Save</button>' : '') +
      '</div></figure>';
  }

  function renderStrip(wrapSel, stripSel, list, isFavStrip) {
    var wrap = document.querySelector(wrapSel), strip = document.querySelector(stripSel);
    if (!wrap || !strip) return;
    if (!list.length) { wrap.hidden = true; strip.innerHTML = ""; return; }
    wrap.hidden = false;
    strip.innerHTML = list.map(function (i) { return cardHTML(i, isFavStrip); }).join("");
  }
  function renderAll() {
    renderStrip("[data-fav-wrap]", "[data-fav-strip]", read(FAV_KEY), true);
    renderStrip("[data-recent-wrap]", "[data-recent-strip]", read(RECENT_KEY), false);
    paintFavButtons();
  }

  document.addEventListener("click", function (e) {
    var favBtn = e.target.closest ? e.target.closest("[data-fav]") : null;
    if (favBtn) {
      var item = itemFrom(favBtn), favs = read(FAV_KEY);
      if (isFav(item.slug)) { favs = favs.filter(function (i) { return i.slug !== item.slug; }); }
      else { favs.unshift(item); }
      write(FAV_KEY, favs.slice(0, 60));
      renderAll();
      return;
    }
    var dl = e.target.closest ? e.target.closest("a[data-dl]") : null;
    if (dl) {
      var rec = read(RECENT_KEY).filter(function (i) { return i.slug !== dl.getAttribute("data-slug"); });
      rec.unshift(itemFrom(dl));
      write(RECENT_KEY, rec.slice(0, 12));
      renderAll();
      return;
    }
    if (e.target.closest && e.target.closest("[data-clear-recent]")) {
      write(RECENT_KEY, []);
      renderAll();
    }
  });

  renderAll();
})();
