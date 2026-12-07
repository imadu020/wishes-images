/* WishPics — Birthday & Occasion Calendar + Next-Occasion Card.
   Device-only: saved names + dates live in this browser's localStorage
   (key wpOccasionsV1). Nothing is uploaded, there is no account, and
   clearing browser data clears the calendar.
   Occasion matching uses ONLY the collection tags already published in
   window.WP_OCCASIONS (built from data_images.py). The catalogue publishes
   NO explicit festival dates, so WP_OCCASIONS dates are null and no
   festival is ever auto-picked — the only dated occasions are the ones
   the visitor saved themselves. Never invent a festival date. */
(function (root) {
  var KEY = "wpOccasionsV1", CAP = 60;

  function isLeap(y) { return (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0; }
  var DAYS = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31];

  /* Next yearly occurrence of month/day on or after `from` (local midnight).
     Feb 29 falls on the next leap year when needed. */
  function nextDateFor(month, day, from) {
    var y = from.getFullYear();
    for (var i = 0; i < 5; i++) {
      var d = new Date(y + i, month - 1, day);
      if (d.getMonth() === month - 1 && d.getDate() === day && d >= from) return d;
    }
    return null;
  }
  function startOfDay(d) { return new Date(d.getFullYear(), d.getMonth(), d.getDate()); }

  /* Keep only well-formed entries whose occasion tag is one of the
     existing collection tags. Unknown tags are dropped, never guessed. */
  function sanitize(list, occasions) {
    if (!Array.isArray(list)) return [];
    var tags = {};
    (occasions || []).forEach(function (o) { tags[o.slug] = true; });
    var out = [];
    list.forEach(function (e) {
      if (!e || typeof e.name !== "string" || !e.name.trim()) return;
      var m = parseInt(e.month, 10), d = parseInt(e.day, 10);
      if (!(m >= 1 && m <= 12) || !(d >= 1 && d <= DAYS[m - 1])) return;
      if (!tags[e.occasion]) return;
      out.push({ name: e.name.trim().slice(0, 40), month: m, day: d, occasion: e.occasion });
    });
    return out.slice(0, CAP);
  }

  function matchOccasion(entry, occasions) {
    var found = null;
    (occasions || []).forEach(function (o) { if (o.slug === entry.occasion) found = o; });
    return found;
  }

  /* Saved entries sorted by their next occurrence (soonest first). */
  function sortUpcoming(entries, from) {
    var base = startOfDay(from || new Date());
    return entries.map(function (e) {
      return { entry: e, date: nextDateFor(e.month, e.day, base) };
    }).filter(function (x) { return x.date; })
      .sort(function (a, b) { return a.date - b.date; });
  }

  /* The chronologically next dated occasion: the visitor's own saved
     dates, plus any collection whose published occasion data carries an
     explicit date (none do today — those are simply never candidates). */
  function nextOccasion(entries, occasions, from) {
    var base = startOfDay(from || new Date());
    var best = null;
    sortUpcoming(entries, base).forEach(function (x) {
      if (!best) best = { kind: "saved", entry: x.entry, date: x.date, occasion: matchOccasion(x.entry, occasions) };
    });
    (occasions || []).forEach(function (o) {
      if (!o.date) return; /* no explicit published date — not auto-picked */
      var parts = String(o.date).split("-");
      if (parts.length !== 2) return;
      var d = nextDateFor(parseInt(parts[0], 10), parseInt(parts[1], 10), base);
      if (d && (!best || d < best.date)) best = { kind: "occasion", entry: null, date: d, occasion: o };
    });
    return best;
  }

  function ymd(d) {
    function p(n) { return (n < 10 ? "0" : "") + n; }
    return d.getFullYear() + p(d.getMonth() + 1) + p(d.getDate());
  }

  /* One VEVENT per saved date, each a yearly recurrence — exactly the
     saved dates, nothing added. */
  function buildICS(entries, occasions, now) {
    var base = startOfDay(now || new Date());
    var stamp = ymd(base) + "T000000Z";
    var lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//WishPics//Occasion Calendar//EN", "CALSCALE:GREGORIAN"];
    entries.forEach(function (e, i) {
      var occ = matchOccasion(e, occasions);
      var label = occ ? occ.name : e.occasion;
      var start = nextDateFor(e.month, e.day, base);
      if (!start) return;
      lines.push("BEGIN:VEVENT");
      lines.push("UID:wp-occ-" + i + "-" + e.month + "-" + e.day + "-" + e.occasion + "@wishes-images.pages.dev");
      lines.push("DTSTAMP:" + stamp);
      lines.push("DTSTART;VALUE=DATE:" + ymd(start));
      lines.push("RRULE:FREQ=YEARLY");
      lines.push("SUMMARY:" + (e.name + " — " + label).replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,"));
      lines.push("END:VEVENT");
    });
    lines.push("END:VCALENDAR");
    return lines.join("\r\n") + "\r\n";
  }

  var api = {
    KEY: KEY, nextDateFor: nextDateFor, sanitize: sanitize,
    matchOccasion: matchOccasion, sortUpcoming: sortUpcoming,
    nextOccasion: nextOccasion, buildICS: buildICS
  };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.WPCalendar = api;

  /* ---------------- browser UI (skipped under Node/tests) ---------------- */
  if (typeof document === "undefined") return;
  var OCC = root.WP_OCCASIONS || [];

  function read() {
    try { return sanitize(JSON.parse(localStorage.getItem(KEY) || "[]"), OCC); }
    catch (e) { return []; }
  }
  function write(list) {
    try { localStorage.setItem(KEY, JSON.stringify(list.slice(0, CAP))); } catch (e) { /* private mode */ }
  }
  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
  }
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function fmt(d) { return d.getDate() + " " + MONTHS[d.getMonth()] + " " + d.getFullYear(); }

  function renderCalendar() {
    var listEl = document.querySelector("[data-occ-list]");
    var strip = document.querySelector("[data-coming-strip]");
    var wrap = document.querySelector("[data-coming-wrap]");
    if (!listEl && !strip) return;
    var entries = read();
    var upcoming = sortUpcoming(entries, new Date());
    if (listEl) {
      listEl.innerHTML = entries.length ? entries.map(function (e, i) {
        var occ = matchOccasion(e, OCC);
        return '<li><strong>' + esc(e.name) + '</strong> — ' + e.day + " " + MONTHS[e.month - 1] +
          " · " + esc(occ ? occ.name : e.occasion) +
          ' <button type="button" class="link-btn" data-occ-del="' + i + '">Remove</button></li>';
      }).join("") : '<li class="small">No saved occasions yet — add the first one above.</li>';
    }
    if (strip && wrap) {
      if (!upcoming.length) { wrap.hidden = true; strip.innerHTML = ""; }
      else {
        wrap.hidden = false;
        strip.innerHTML = upcoming.slice(0, 3).map(function (x) {
          var occ = matchOccasion(x.entry, OCC);
          if (!occ) return "";
          return '<figure class="img-card">' +
            '<a class="img-link" href="' + occ.imagePage + '"><img src="' + occ.thumb + '" alt="" loading="lazy" width="540" height="1080"></a>' +
            '<figcaption>' + esc(x.entry.name) + " — " + esc(occ.name) + "<br>" + fmt(x.date) + '</figcaption>' +
            '<div class="card-actions"><a class="btn small" href="/name-card/">Make a name card</a>' +
            '<a class="btn small ghost" href="' + occ.page + '">More pictures</a></div></figure>';
        }).join("");
      }
    }
  }

  function initCalendar() {
    var form = document.getElementById("occ-form");
    if (form) {
      form.addEventListener("submit", function (ev) {
        ev.preventDefault();
        var name = document.getElementById("occ-name").value;
        var dv = document.getElementById("occ-date").value; /* yyyy-mm-dd */
        var occ = document.getElementById("occ-occasion").value;
        if (!name.trim() || !/^\d{4}-\d{2}-\d{2}$/.test(dv)) return;
        var parts = dv.split("-");
        var entries = read();
        entries.push({ name: name, month: parseInt(parts[1], 10), day: parseInt(parts[2], 10), occasion: occ });
        write(sanitize(entries, OCC));
        form.reset();
        renderCalendar();
      });
      document.addEventListener("click", function (e) {
        var del = e.target.closest ? e.target.closest("[data-occ-del]") : null;
        if (del) {
          var entries = read();
          entries.splice(parseInt(del.getAttribute("data-occ-del"), 10), 1);
          write(entries);
          renderCalendar();
          return;
        }
        if (e.target.closest && e.target.closest("[data-ics-export]")) {
          /* Genuine download: the .ics is generated here and downloads
             directly. No Smartlink URL exists for this site yet (see
             CHAIN_OWED item 11) — when keys land, wire the once-per-session
             pattern in that same pass; until then this stays 100% direct. */
          var blob = new Blob([buildICS(read(), OCC, new Date())], { type: "text/calendar" });
          var a = document.createElement("a");
          a.href = URL.createObjectURL(blob);
          a.download = "wishpics-occasions.ics";
          a.click();
          setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
        }
      });
    }
    renderCalendar();
  }

  /* Next-Occasion Card: on the Name Card Maker, pre-fill for the next
     dated occasion (the visitor's next saved date; a collection occasion
     is only ever used if its published data carries an explicit date). */
  function initNextCard() {
    var banner = document.querySelector("[data-next-occasion]");
    var nameInput = document.getElementById("nc-name");
    if (!banner || !nameInput) return;
    var next = nextOccasion(read(), OCC, new Date());
    if (!next || !next.occasion) return;
    var greetSel = document.getElementById("nc-greeting");
    var who = next.entry ? next.entry.name : next.occasion.name;
    banner.hidden = false;
    banner.textContent = "Coming up: " + who + " — " + next.occasion.name + " on " + fmt(next.date) +
      ". The maker below is pre-filled for it — change anything you like.";
    if (next.entry) {
      nameInput.value = next.entry.name;
      nameInput.dispatchEvent(new Event("input", { bubbles: true }));
    }
    if (greetSel && next.occasion.greeting) {
      var matched = false;
      Array.prototype.forEach.call(greetSel.options, function (o) {
        if (o.text === next.occasion.greeting || o.value === next.occasion.greeting) {
          greetSel.value = o.value || o.text; matched = true;
        }
      });
      if (matched) greetSel.dispatchEvent(new Event("change", { bubbles: true }));
    }
  }

  function init() { initCalendar(); initNextCard(); }
  /* Deferred scripts run before DOMContentLoaded, so waiting for it also
     guarantees namecard.js has initialised before the pre-fill applies. */
  if (document.readyState === "complete") init();
  else document.addEventListener("DOMContentLoaded", init);
})(typeof window !== "undefined" ? window : this);
