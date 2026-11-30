# MEASUREMENTS — news-image-20261129 S1 (archetype v43 iter2, N29 copy)

Built from FACTS-S1.md (verified copy; supersedes STORIES.md). build_page.py
and main.py re-authored wholesale in this session (P19 — nothing copied from
design-v43/). All text measured with real Liberation font metrics before
drawing; the build reports overflows instead of clipping.

## Artifact
- entry.png: 1024×1024, **223,056 bytes** (≤1 MiB ✓),
  sha256 `0bfc41c03f339d2c188dfe2882229742feb1cf90a7db98ae3a03ad421feeaa78`
- preview-300.png: true 300×300 LANCZOS downscale
- zoom300-top.png / zoom300-bottom.png: preview-300 upscaled ×3 NEAREST
  (exact 300px pixel info, no smoothing) — basis for the survival grades
- Overflow count: **0** (script-tracked, final run `overflows 0 []`, also
  visually verified on the full render). Content ends y=1019 (limit 1020).
- Pod-sim: main.py run twice under `python3 -S -P -s` in a clean dir with a
  read-only source copy and writable output dirs — both runs exit 0, both
  outputs byte-identical to committed entry.png:
  run1 `0bfc41c0…a78`, run2 `0bfc41c0…a78`, committed `0bfc41c0…a78`.
  A third no-env run (fallback /output) also exits 0.

## Type sizes (actual, build_page.py)
| Element | Size | Note |
|---|---|---|
| Masthead title / date | 44px / 24px Serif Bold | kept |
| Stat numbers | 25px Serif Bold | kept; labels 10px Sans Bold |
| Hero headlines | 35px Serif Bold, max 3 lines | kept |
| Hero key numbers | 30px Serif Bold, red | kept |
| Hero body | 15px Sans, max 2 lines | kept |
| Hero WHY line | 13px Sans Bold, 1 line, red | kept (see flag: no "WHY:" prefix) |
| Hero illustration band | 84px | literal scenes, see below |
| Secondary headlines | 24px Serif Bold, max 2 lines | kept; grid 4+3+3 |
| Secondary key line | 13px Sans Bold, 1 line, full card width | kept (see flag) |
| Secondary kicker | 8px (4-across row) / 9px (3-across rows) Sans Bold | see flag |
| Wire | 14px Sans, 8 numbered lines | kept |
| Timeline / Date Check / legend / footer | 12px / 11px / 11px / 10px Sans | furniture |

## 300px survival (graded on zoom300-*.png, NEAREST ×3 of the true downscale)
SURVIVES — masthead "THE WORLD IN ONE DAY"; date "Sunday 29 November 2026";
all 6 stat numbers (184 / 70+ / 2M+ / 140 / 10 / 110 / 54.3%).
HEROES — **3/3 headlines fully readable** ("Spain turns right — PP wins, Vox
enters government" · "Tankers on fire in Hormuz — Iran says mines" ·
"Myanmar toll passes 70 — wedding, market, school"); **3/3 key numbers
readable** (PP 132 · VOX 52 / 2M+ BARRELS / 70+ DEAD); **3/3 scenes
recognisable** (flag bands + seat bars PP 132 / PSOE 116 / Vox 52 + ballot box;
supertanker + mine + fire/smoke over strait water; jets + wedding hall with
gold rings + market stall + schoolhouse).
SECONDARIES — **10/10 headlines decipherable at 300px**:
  4 "Taiwan: KMT 11, DPP 10" ✓ · 6 "Labor's 12 years end" ✓ ·
  7 "School blast: 10 dead, 110 hurt" ✓ · 9 "El Niño floods two nations" ✓ ·
  5 "Drone war grinds on into Sunday" ✓ · 8 "Unity talks open in Tel Aviv" ✓ ·
  11 "Swiss vote yes to looser arms exports" ✓ ·
  10 "UN condemns Gaza clinic strike" ✓ · 12 "OPEC+ stalls on 2027 quotas" ✓ ·
  13 "Beach Boys' Mike Love dies, 85" ✓ (softest of the ten, still legible).
Secondary key lines are partly legible at the ×3 zoom (not counted as
surviving — full-size kicker role only). Hero body/WHY, wire, timeline,
date-check, legend do not survive 300px (furniture, same as every broadsheet);
no story's only fact lives in any of those at headline level.

## Illustration checklist — 13/13 cards illustrated, zero text-only
Heroes (84px literal bands): H1 ballot box + Spanish flag colours + parliament
seat bars; H2 supertanker + spiked mine + fire/smoke over strait water;
H3 wedding venue (hall, gold rings) + two jets + market stall + schoolhouse.
Secondaries (56px literal icons): 4 ballot box + checked paper; 5 quadcopter
drone; 6 parliament pediment + columns; 7 schoolhouse + blast star;
8 two figures + table + document; 9 house in floodwater + waves;
10 clinic building + red cross; 11 Swiss flag + ballot; 12 oil barrel +
derrick; 13 guitar + sun/wave.

## Map pins — 13/13
Dotted world map (coarse stylised landmass, lat/lon-placed pins). First render
showed only 11/13 — pin 1 (Madrid) hid under pin 11 (Bern), pin 5 (Kyiv)
under pin 12 (Vienna). Fixed with leader-line offsets for 1, 2, 5, 7, 8, 10,
11, 12; re-verified on a ×2 crop: all 13 numbers individually readable.

## Furniture — all present, full text
Wire 8/8 lines (verified-Sunday only; Pacific Archer date-trap line dropped
per FACTS-S1). UTC timeline 5 items. DATE CHECK box printed in full (incl.
third Hormuz tanker → Monday, SCOTUS AR-15 Wed 2 Dec). HOW SURE legend
printed in full. Footer printed in full. Per-card: number badge, place·region·
beat kicker, status tag chip (OFFICIAL/CONFIRMED/REPORTED/CLAIM), named
source(s) — heroes in a source line, secondaries in the key line.

## Honest flags
- Secondary key line remains 13px bold — below the 14px body floor IF classed
  as body (pre-existing v43 flag; secondaries carry no body text; facts live
  in the headlines).
- Hero WHY line has no literal "WHY:" prefix: the line is printed in red bold
  at 13px (position + colour mark it); the prefix did not fit any of the three
  WHY texts at 13px in 309px.
- H3 WHY wording: "Genocide verdict: wedding, market, school." — the word
  "genocide" is kept; the "one week ago" timing from FACTS-S1's WHY did not
  fit at 13px on one line (55 chars = 330px > 309px). The verdict framing is
  preserved; the timing is the only dropped element.
- Shortened headlines (wording only, no figure/date/attribution changed):
  C6 "Labor's 12 years end" ("in Victoria" carried by the kicker);
  C9 "El Niño floods two nations" ("swamp" dropped). Hero bodies likewise
  shortened to 2 lines; all figures, dates and attributions match FACTS-S1.
- Kicker font is 8px in the 4-across row (9px elsewhere) so place·region·beat
  + tag chip fit the 242px cards.
- The dotted map is a coarse stylised landmass (approximate continents), not
  a precise coastline; pins are placed by true lat/lon with offsets where
  cities collide.
- Hero 3's jets read as dark silhouettes at 300px (shape + venue carry the
  scene); the dashed fall path from the iter2 prototype was not carried over.
