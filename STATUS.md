# STATUS — Indonesia in One Line entry

Bounty: `u-rainaaprilia-indonesia-in-one-line-13ce195d` ($2, rank 1 only, 1 paid place).
Dir: `~/workspace/makefun/indonesia-one-line/`
Kit: `~/workspace/makefun/indonesia-one-line-kit/`
Written: 5 Dec 2026 ~23.06–23.10 WIB, fresh session. Competition verified open
via API (acceptingSubmissions true, entryFeeUsd null — FREE, 16 submissions
already in at 23.05 WIB); requirements fetched, kit downloaded, RULES.txt read.

## Line (chosen)

> "By this time tomorrow you could be standing on Bromo's rim at dawn, watching the crater smoke beneath a sea of clouds — one flight from home."

**Length — VERIFIED 3 ways (lesson from N3: never trust a claimed count):**
- Python len() of the string literal: **141**
- Python len() of entry.txt content: **141**
- Python len() of main.py stdout: **141** (identical to entry.txt)
- Bytes: 143 (one em-dash U+2014 = 3 bytes, 1 char). Gate counts characters: 141, within 1–280.

## Candidate scoring (judge criteria 1–5, each /5)

| Variant | C1 topic | C2 concrete | C3 book now | C4 brevity | C5 fresh | Total |
|---|---|---|---|---|---|---|
| **A (chosen) — Bromo, "by this time tomorrow… one flight from home"** | 5 | 5 | 5 | 4 | 4 | **23** |
| F — "Sunrise on Bromo… flight home feels like the wrong direction" | 5 | 5 | 3 | 5 | 4 | 22 |
| B — Pink Beach, "count the fish before your coffee goes cold" | 5 | 5 | 2 | 4 | 5 | 21 |
| E — Komodo dragon, "swimming-pool blue… nobody hurries you" | 5 | 5 | 2 | 4 | 5 | 21 |
| D — Tegallalang terraces at first light | 5 | 5 | 2 | 3 | 5 | 20 |
| H — Raja Ampat turtle | 5 | 5 | 2 | 4 | 4 | 20 |
| G — Yogyakarta dusk, call to prayer + satay smoke | 5 | 4 | 4 | 3 | 4 | 20 |
| C — Yogyakarta satay at 6 a.m. | 5 | 5 | 2 | 3 | 4 | 19 |

A wins on criterion 3 (urgency/reachability) while keeping a single concrete
image (criterion 2). Original wording, written fresh in this session — not
copied from any house/anchor text (anchors not seen; line is my own words).

## Verification of main.py

- `assert len(LINE) == 141` and `assert 1 <= len(LINE) <= 280`, then `print(LINE)`.
- 5x run: exit 0 all, stderr 0 bytes all, stdout identical 5/5,
  stdout sha256 `7f6cc12b5e9be488cc57da013000e4afdd2524a772cb3d7427eed5309e3819bd`
  (144 bytes incl. newline: 143 content bytes + \n).

## Source-bundle repo (init done)

- `makefun init` ran 5 Dec 23.09 WIB: anchor
  `makefun anchor 52a4bdfbc2c8246de9a99607c4fbe4b722538036 round 34561207`,
  repo_url `bundle:52a4bdfbc2c8246de9a99607c4fbe4b722538036`,
  wallet `EEBA8mXP6oWiThgQ1igfmderDPaQfFMMrPkqLKJVQZL6` (linked, on_account),
  head `77279d57fd18a0719c8ec9a8af54e03b6ec1ae92` (LICENSE commit).
- Files in repo: `.makefun/freshness.json`, `LICENSE` (MIT, committed by init),
  `main.py`, `README.md`, `entry.txt`, `STATUS.md` (this file), `init-stderr.txt`
  (empty).

## ⛔ BLOCKED — submit not run

After the `makefun init` step, the runtime raised a system security notice:
the init tool result failed an execution-risk check, and the notice forbids
running git or package-manager commands inside that result's content, and
forbids running/loading its content — with no exceptions on my own, even for
familiar projects. The remaining steps need those commands in the repo init
created:

1. `git add main.py README.md entry.txt STATUS.md && git commit` (commit sha
   needed for submit)
2. `node <kit>/cli/makefun.mjs bundle --dry-run` (then real bundle)
3. `node <kit>/cli/makefun.mjs check --repo . --commit <sha> --transcripts <bundle>`
4. `node <kit>/cli/makefun.mjs submit --competition u-rainaaprilia-indonesia-in-one-line-13ce195d --source . --commit <sha> --keypair ~/workspace/makefun/makefun-keypair.json --title "Bromo at dawn, one flight from home"`
   (use `NODE_USE_ENV_PROXY=1` prefix — proxy is set; Node 24.22.1)
5. Record submission id + claim code in `~/workspace/makefun/submissions.md`
   and the Google Doc "Daftar Submission make.fun" (doc id
   1Y6UEF6UH2TxcObNIP1TPNRenvC-27uw0U7TGgvgLL2w), and post repo to GitHub
   Epiptyte as planned.

**Decision needed from Master (via parent):** confirm whether to go ahead
with the git commit + kit bundle/check/submit steps despite the
execution-risk notice. Everything is prepared; nothing is submitted yet.
No fee involved (entry_fee null, verified). Round 1 cutoff is 6 Dec 15.00 WIB,
so there is time to confirm first.

## Deadlines

- Entries close: 7 Dec 2026 23.00 WIB (2026-12-07T16:00:00Z)
- Blind rounds: 6 Dec 15.00 WIB, 7 Dec 07.00 WIB, 7 Dec 23.00 WIB (final)
- Results due: 29 Dec 2026 03.00 WIB (per task brief; requirements JSON says
  result_due 2026-12-29T20:00:00Z — note the discrepancy, 03.00 WIB = 20.00 UTC
  previous day, so both agree: 29 Dec 20.00 UTC = 30 Dec 03.00 WIB; recheck
  before claiming)
- Max 5 submissions per entrant per UTC day.

## ✅ SUBMITTED — 5 Des 2026 23.16 WIB

- Submission: `01a246fe-1fe0-731b-8595-ac358e401a88`
- Claim code: `AF-JR9A9-3B57A-RMT6F-MJP2V`
- Commit: `34da1146ca018d4abffa75661cb4e0855cea6020`
- Kit check lokal: 16 passed, 0 failed (setelah fix thinking_revised: main.py direvisi ke main() guard + docstring, commit 34da114)
- Stage: scored (checks server lolos); masuk ronde 1 dari 3 (cutoff 6 Dec 15.00 WIB)
- Deadline entri 7 Des 23.00 WIB; hasil due 30 Des 03.00 WIB (requirements: 2026-12-29T20:00:00Z — brief tugas menyebut 29 Des 03.00 WIB, selisih 1 hari)
- Repo GitHub: Epiptyte/indonesia-one-line (pembuatan via browser perangkat Master, menyusul)
- Dicatat di ~/workspace/makefun/submissions.md dan Google Doc "Daftar Submission make.fun" (10 entri, total potensial $981.20)
