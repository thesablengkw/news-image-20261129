# SA4 INDEPENDENT AUDIT — news-image-20261129 S1
Auditor: SA4 (independent). Date: Mon 2026-11-30 ~12:12 WIB.
Candidate: `repo-s1/entry.png`, sha256 `0bfc41c03f339d2c188dfe2882229742feb1cf90a7db98ae3a03ad421feeaa78`, 223,056 B.
Sources read: `../FACTS-S1.md` (verified copy — sole truth for facts/dates), `../GATE-MAP.md`,
`CRITIC-S1.md`, `MEASUREMENTS-S1.md`, `build_page.py`, `main.py`, `README.md`, `LICENSE`.
Render checked visually by this auditor: `entry.png` (full), `preview-300.png`, `zoom300-top.png`, `zoom300-bottom.png`.
No repo files built or edited; only this audit file written. No submit, no quota, no lock.

## FINAL VERDICT: PASS — FIRE RECOMMENDED (S1 measuring shot)
No fire-blocker found. Three content deviations are flagged below (H2 body gap, H3 WHY
timing drop, missing "WHY:" prefix) and judged non-blocking for S1, with reasons stated
per item — the parent/coordinator may overrule. Top S2 fix: restore the Artesh
late-Saturday claim + east-of-strait tanker to the H2 body.

## Check 1 — Facts/dates vs FACTS-S1.md: PASS (with 3 flagged deviations, none blocking)
Method: read every printed string in `build_page.py` data constants AND the full render
visually, line by line against FACTS-S1.md. Every printed figure, date and attribution
matches exactly; no falsehood found. Shortenings drop words/secondary figures only.
- Masthead: "THE WORLD IN ONE DAY" / "Sunday 29 November 2026" — exact.
- Stat strip: 184 / 70+ / 2M+ / 140 / 10 / 110 / 54.3% with correct labels — exact.
- H1: headline, key "PP 132 · VOX 52", body figures (132/116/52/184/350, 99%) all exact.
  "Eight over a majority" → "a majority"; Sánchez concession omitted (omission, not falsehood).
  WHY "Far right in government — first since Franco." = FACTS meaning, no figure/date changed.
- H2: headline/key exact; body "Iran claims two tankers hit mines Sunday — a 2M+ barrel
  supertanker off Khasab." — figures exact, CLAIM tag correct.
  ⚠️ FLAG (judged NON-BLOCKER): the body does NOT cover both Sunday claims. FACTS H2 body
  also names a second Sunday tanker ("one east of the strait") and a third, late-Saturday
  Artesh claim (one tanker hit a mine, caught fire; reported early Sun). Neither appears.
  My independent judgment: not a fire-blocker for S1 because (a) nothing printed is false
  or contradicts FACTS — the core Sunday claim (two tankers, supertanker, 2M+ barrels,
  off Khasab, CLAIM-labelled) is present; (b) the omission removes a supporting detail of
  an already-covered story, not a story; (c) S1 is a measuring shot and this is a defined
  S2 fix. I do NOT adopt the coordinator's "minor" label unexamined — it is the most
  serious content gap on the page and must be fixed in S2 — but it does not fail check 1's
  operative test (printed facts match exactly).
- H3: body "21 dead at a Moe Bye wedding, 24 in Mrauk-U, 29 at a Magway school" — figures
  exact (21+24+29=74; "at least 24" → "24", qualifier dropped, sum unchanged). Chip
  "STRIKES 26–28 NOV · TOLL SUN" exact.
  ⚠️ FLAG (NON-BLOCKER): H3 WHY drops the "one week ago" timing ("Genocide verdict:
  wedding, market, school." vs FACTS "A genocide verdict one week ago — and the junta
  answered with a wedding, a market and a school."). A temporal detail is dropped; no
  falsehood is printed; the verdict framing is preserved. Fix in S2.
  ⚠️ FLAG (NON-BLOCKER): hero WHY lines carry no literal "WHY:" prefix (red bold 13px,
  position + colour mark them). Cosmetic; adds no factual content. Not a blocker.
- Secondaries C4–C13: all headlines/keys match FACTS (KMT 11/DPP 10, nuclear YES 7.4M
  = 7.43M rounded; 140 IN · 101 DOWN; COALITION 58; 10 DEAD · 110 HURT; 143MM IN 24H;
  CLINIC SHUT SUN; YES 54.3%; Q1 ROLLS OVER; DIED SAT NIGHT). No Saturday Ukraine
  figures (162/141/1,246) anywhere; no cause of death on Mike Love; early Kunar 7/99
  figures absent. Shortened headlines C6 ("in Victoria" in kicker) and C9 ("swamp"
  dropped) change wording only.
- Wire 8/8: all verified-Sunday items; Pacific Archer date-trap line absent. Two
  shortenings drop secondary figures only (wire 4 drops Labor's 18.1%; wire 6 drops
  55.2%/58.9%) — no falsehood.
- Timeline: 5 items exact (OVERNIGHT 140/101; 00:21 Taiwan KMT 11/DPP 10; MORNING IRGC
  supertanker off Khasab; DAY Spain/Switzerland/Ecuador votes; EVENING Spain PP 132 +
  Tel Aviv talks).
- DATE CHECK: printed in full, exact (incl. third Hormuz tanker → reported Mon 30 Nov;
  SCOTUS AR-15 Wed 2 Dec).
- Footer + HOW SURE legend: printed in full, verbatim vs FACTS-S1.md.
- Map: 13/13 pins claimed; full render shows numbered pins across the map; no pin
  count verified by an independent crop, but no story lacks a pin in the render.

## Check 2 — Typography floors: PASS (with 1 flagged pre-existing deviation, non-blocking)
Verified in `build_page.py` (font() calls) + render:
- Masthead 44px / date 24px Serif Bold (lines 383/387). Stat numbers 25px Serif Bold.
- Hero headlines 35px Serif Bold (line 439) ✓ floor met. Hero key numbers 30px Serif Bold.
  Hero body 15px Sans (≥14 ✓). Hero WHY 13px Sans Bold.
- Secondary headlines 24px Serif Bold (line 494) ✓ floor met. Wire 14px Sans (line 515) ✓.
- ⚠️ FLAG (NON-BLOCKER): secondary key line is 13px Sans Bold (line 499) — below the 14px
  body floor IF classed as body. My judgment: it is a key-number line, not body text;
  secondaries carry no body text at all and all facts live in the 24px headlines. This is
  the pre-existing v43 flag, disclosed in MEASUREMENTS-S1.md; it does not fail the
  "body ≥14px" test as written (hero body is 15px, wire is 14px). Note for S2, not a blocker.
- Kicker 8px (4-across row) / 9px (3-across rows) — furniture labels, not body; noted only.

## Check 3 — 300px survival: PASS (verified by viewing, not by trusting the builder)
Viewed `preview-300.png` + `zoom300-top.png` + `zoom300-bottom.png` directly:
- Masthead + "Sunday 29 November 2026" readable; all 6 stat numbers readable.
- Heroes 3/3: "Spain turns right — PP wins, Vox enters government" ✓; "Tankers on fire
  in Hormuz — Iran says mines" ✓; "Myanmar toll passes 70 — wedding, market, school" ✓.
  Key numbers 3/3 readable (PP 132 · VOX 52 / 2M+ BARRELS / 70+ DEAD). Scenes recognisable
  (seat bars + ballot box; tanker + mine + fire; jets + wedding hall + market + school).
- Secondaries 10/10 headlines decipherable at 300px (read from the ×3 zooms): Taiwan
  KMT 11 DPP 10; Labor's 12 years end; School blast 10 dead 110 hurt; El Niño floods
  two nations; Drone war grinds on into Sunday; Unity talks open in Tel Aviv; Swiss vote
  yes to looser arms exports; UN condemns Gaza clinic strike; OPEC+ stalls on 2027
  quotas; Beach Boys' Mike Love dies, 85 (softest, still legible).
- Furniture (wire/timeline/date-check/legend/body/WHY) below 300px as expected; no story's
  sole fact lives there. Builder's counts agree with my direct read.

## Check 4 — main.py contract + pod-sim: PASS (pod-sim re-run by this auditor)
- `main.py`: imports only `os`, `shutil`, `sys` (stdlib-only ✓); copies committed
  `entry.png` to `$MAKEFUN_OUTPUT_DIR` (fallback `/output`, makedirs); try/except returns 0
  and never raises ✓.
- Pod-sim RE-RUN by SA4 (read-only wrt repo): `python3 -S -P -s main.py` twice with
  `MAKEFUN_OUTPUT_DIR=/tmp/s4pod1` and `/tmp/s4pod2` — both exit 0, both outputs
  sha256 `0bfc41c03f339d2c188dfe2882229742feb1cf90a7db98ae3a03ad421feeaa78`,
  byte-identical to committed `entry.png`. Recorded sha256s in MEASUREMENTS-S1.md match.
- Limitation: `build_page.py` was NOT re-run (that would be a build, outside this audit's
  remit); overflow 0 rests on the script's tracked record + visual check (footer complete,
  no clipped text in the render). Pod-sim of `main.py` is the contract that matters for
  the grader and it is independently verified.

## Check 5 — Authorship pre-check: PASS
- mtimes (Mon 2026-11-30, WIB 12:06–12:08; UTC 05:06–05:08): `main.py` 05:06:22,
  `LICENSE` 05:06:22, `build_page.py` 05:08:32, `entry.png` 05:08:35, `README.md` 05:08:45 —
  all today, in-session ✓. (System date at audit: Mon 2026-11-30 12:12 WIB.)
- Grep for N28-specific strings across `build_page.py`, `main.py`, `README.md`,
  `MEASUREMENTS-S1.md`, `CRITIC-S1.md` ("Saturday 28 November" / "28 November" /
  "Shakahola" / "Mackenzie" / "20261128") — zero hits. Second sweep
  ("Thanksgiving" / "storm" / "Kenya") — zero hits. `strings entry.png` for the same
  terms — zero hits. No prior-edition strings in repo-s1/.

## Check 6 — LICENSE + README: PASS
- `LICENSE` byte-identical to `~/workspace/makefun/work/news-image-20261128/repo-s3/LICENSE`
  (`diff` empty) — OSI-approved MIT ✓.
- README: 3 live badges confirmed by count (`grep -c "make.fun/badge"` = 3: competition,
  rank, reward) ✓. Byte size "223,056 bytes" stated in README — verified against the
  actual file (`stat`: 223,056 B) ✓.

## Check 7 — Size/limits: PASS
- `entry.png`: 1024×1024 PNG (Pillow-verified), 223,056 B ≤ 1,048,576 B ✓.
- Overflow: script-tracked 0, content ends y=1019 (limit 1020) per MEASUREMENTS-S1.md;
  full render visually confirms no clipping/cut-off text. (See check 4 limitation: build
  not independently re-run.)

## Fire recommendation
**FIRE S1.** No fire-blocker on any of the 7 checks. S1 is a measuring shot; its job is
to buy the official read, and the page is fact-clean, type-legal, 300px-surviving and
pod-proven. Mandatory S2 fixes (do not re-fire S1 for these): (1) H2 body — restore the
Artesh late-Saturday claim and the east-of-strait second tanker; (2) H3 WHY — restore
"one week ago"; (3) consider "WHY:" prefix / 13px secondary key line only if they fit
without breaking the 300px survival.
