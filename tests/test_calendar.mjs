/* WishPics Wave D — calendar / next-occasion tests (Node, no deps).
   Covers: saved-date ordering, "next occasion" across a year boundary,
   .ics containing exactly the saved dates as yearly recurrences, and
   occasion matching restricted to existing collection tags (with no
   invented festival dates: every published occasion date is null, so
   with nothing saved there is no next occasion). */
import { createRequire } from "module";
import fs from "fs";
const require = createRequire(import.meta.url);
const Cal = require("../assets/js/calendar.js");

let fails = 0;
function ok(cond, msg) { if (!cond) { fails++; console.log("FAIL:", msg); } else console.log("pass:", msg); }

/* Occasions exactly as built into the homepage (existing collection tags). */
const home = fs.readFileSync(new URL("../index.html", import.meta.url), "utf8");
const m = home.match(/window\.WP_OCCASIONS=(\[.*?\]);/s);
ok(!!m, "WP_OCCASIONS embedded on homepage");
const OCC = JSON.parse(m[1]);
ok(OCC.length === 23, `23 collection tags (got ${OCC.length})`);
ok(OCC.every(o => o.date === null), "no occasion carries an invented explicit date");
ok(OCC.every(o => o.thumb && o.full && o.imagePage && o.greeting), "every occasion carries a fitting existing image + greeting");

const saved = [
  { name: "Priya", month: 1, day: 2, occasion: "happy-birthday" },
  { name: "Ahmed", month: 12, day: 30, occasion: "happy-birthday" },
  { name: "Mummy", month: 12, day: 28, occasion: "janmdin-mubarak" },
];
const clean = Cal.sanitize(saved, OCC);
ok(clean.length === 3, "all valid saved entries kept");

/* Ordering: from 27 Dec 2026 → 28 Dec, 30 Dec, then 2 Jan (next year). */
const up = Cal.sortUpcoming(clean, new Date(2026, 11, 27));
ok(up.map(x => x.entry.name).join(",") === "Mummy,Ahmed,Priya", "saved dates sorted by next occurrence across the year boundary");
ok(up[2].date.getFullYear() === 2027 && up[2].date.getMonth() === 0 && up[2].date.getDate() === 2, "January birthday rolls into the next year");

/* Next occasion picks the chronologically next saved date across a year boundary. */
const nx = Cal.nextOccasion(clean, OCC, new Date(2026, 11, 31));
ok(nx && nx.entry && nx.entry.name === "Priya" && nx.date.getFullYear() === 2027, "next occasion from 31 Dec is the 2 Jan birthday");
const nx2 = Cal.nextOccasion(clean, OCC, new Date(2026, 11, 29));
ok(nx2 && nx2.entry.name === "Ahmed", "next occasion from 29 Dec is the 30 Dec birthday");
ok(Cal.nextOccasion([], OCC, new Date(2026, 11, 29)) === null, "nothing saved + no published dates → no next occasion (no festival date invented)");

/* Matching uses only existing tags. */
ok(Cal.matchOccasion(clean[0], OCC).slug === "happy-birthday", "entry matches its existing collection tag");
const bogus = Cal.sanitize([{ name: "X", month: 5, day: 5, occasion: "made-up-festival" }], OCC);
ok(bogus.length === 0, "entry with a non-existent occasion tag is dropped, never guessed");
const bad = Cal.sanitize([{ name: "Y", month: 2, day: 30, occasion: "happy-birthday" }, { name: "", month: 1, day: 1, occasion: "happy-birthday" }], OCC);
ok(bad.length === 0, "impossible dates and empty names are dropped");
const leap = Cal.nextDateFor(2, 29, new Date(2026, 2, 1));
ok(leap.getFullYear() === 2028 && leap.getMonth() === 1 && leap.getDate() === 29, "Feb 29 resolves to the next leap year");

/* .ics: exactly the saved dates, each a yearly recurrence. */
const ics = Cal.buildICS(clean, OCC, new Date(2026, 11, 27));
const events = ics.split("BEGIN:VEVENT").length - 1;
ok(events === clean.length, `.ics has exactly the ${clean.length} saved dates as events (got ${events})`);
ok((ics.match(/RRULE:FREQ=YEARLY/g) || []).length === clean.length, "every event is a yearly recurrence");
ok(ics.includes("DTSTART;VALUE=DATE:20261228") && ics.includes("DTSTART;VALUE=DATE:20261230") && ics.includes("DTSTART;VALUE=DATE:20270102"), ".ics DTSTARTs are the saved month/day pairs at their next occurrence");
ok(ics.startsWith("BEGIN:VCALENDAR") && ics.trimEnd().endsWith("END:VCALENDAR"), ".ics is a well-formed calendar shell");
const empty = Cal.buildICS([], OCC, new Date(2026, 0, 1));
ok((empty.split("BEGIN:VEVENT").length - 1) === 0, "empty calendar exports zero events");

if (fails) { console.log(`\n${fails} FAILURES`); process.exit(1); }
console.log("\nAll calendar tests passed.");
