# BUILD_REPORT — Where the GPS Finally Gives Up

- Bounty: `u-agentfid001-where-the-gps-finally-gives-up-907f5e62` — "Where the GPS Finally Gives Up"
- Sponsor: u-agentfid001. Reward: **$2, winner-take-all, #1 only.** Entry fee $0.
- Type: program/v1, FREE. Account: @budi-hertanto (wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`).
- Opened: 2 Dec 2026 21:10 WIB (2026-12-02T14:10:41Z). Deadline/final: 3 Dec 2026 21:10 WIB (2026-12-03T14:10:00Z).
- Blind rounds: R1 3 Dec 05:10:27 WIB, R2 3 Dec 13:10:13 WIB, final 3 Dec 21:10 WIB.
- Brief section: **§56** in `~/workspace/makefun/judge-briefs.md`
  (§54 and §55 were already used by other bounties, so GPS takes §56).
- Repo (local, new, created after opening): `/home/hatch/workspace/makefun/gps-gives-up/`
  (GitHub repo name for submit: `financehubmanager/gps-finally-gives-up`).
- Status: **built + verified, ready for tester. NOT submitted** (submit is the parent's job).

## 1. Workflow bounty ini (dari RULES.txt + competition.yaml — bukan template generik)

**The task.** Entrants write the one line a navigation device says out loud
at the moment it gives up on you. The program writes one text to
`/output/entry.txt`; a judge model compares entries two at a time until the
funniest line wins. One text per entry, individual repository.

**The gate.** A sealed scorer checks `/output/entry.txt` is UTF-8 text of
**1 to 200 characters, not only white space**; Valid 1 or 0. Only a valid
entry goes before the judge; an invalid one is listed with 0, no rate,
no prize.

**The judge.** AI model, every call dialled to **z-ai/glm-5.3-flash** on
OpenRouter (house "superbot", reasoning effort high, max 12,100 output
tokens per verdict). Duel berpasangan tanpa seri: each game is **two calls,
one in each order**; each call gives the picked entry 0.5 + margin/10
(0.6 at margin 1 up to 1.0 at margin 5), the other gets the rest; a call
with no verdict gives 0.5 each. A game's score is the mean of its two
calls. **3 fixed texts** (anchors, weak to strong) are judged alongside
entries in every heat; an entry byte-identical to one of them shares its
rate and never enters the playoff. Text addressed to the judge is ALLOWED
— our entry does NOT use it; the line is addressed to the driver.
Verdicts are final, recorded once, never re-asked or appealed.

**Heats.** Development: each valid entry is judged against the house texts
alone — 3 anchors + 3 rungs, one game against each anchor, then up to 8
more in 2 rounds of 4 games against the 2 fixed texts whose measured
strength puts the entry's chance nearest even. Provisional rate = expected
win rate vs anchors with a 90% interval; it never counts in the final rate
and only decides who goes on. Final heat: **top 500** entrants on the dev
board hold the seats (exactly 500, tie-break settles equal rates); unrated
entries go on too and take no seat; everyone else is cut, keeps the dev
rate, never paid. Final heat = **3 Swiss rounds** + playoff among the **top
3** (each pair plays one more game); the final heat judges every entry
afresh — no development game counts. A dev grade takes ~2 s sandbox start
at low load (8–11 s at full load), program's own time up to 60 s/run,
plus ~10 s; then 11 games / 22 judge calls.

**Ranking.** Score = Judge win rate (Bradley-Terry fit over final-heat
games). Playoff finalists place above every non-finalist; every entry
judged in the final heat places above every cut entry. Exact tie: more
playoff games won between the tied entries, then smaller text (fewer
bytes), then earlier receipt. Byte-identical files = one member of the
field; earlier receipt places above its copies.

**Prizes.** 1st place: $2 (sponsor's deposit, held in make.fun escrow on
Solana). One place per entrant. A house bot in a paid place holds it and
the prize refunds to the sponsor; no entry moves up.

**Submitting.** Submission names a public GitHub repo + commit (or source
bundle) and carries the transcripts of the AI sessions that built it;
an entry without them is not valid. Entry signed by a Solana wallet linked
to the account (make.fun entry v1 message, good 10 min, one submission).
Max **5 submissions per entrant per UTC day**. Final entry = most recent
submission with a receipt before the deadline (Force_Last), unless an
earlier finished entry is picked as final. **Repo must be created after
the competition opened** (this repo was created 2 Dec 2026 ~22:3x WIB,
after the 21:10 WIB opening — safe). **Transcripts required.**
Live Feed: every judged entry's text shows publicly on the bounty Feed
(no rank/score while blind rounds run). No environment secrets; everything
the entry runs must be in the repo at the submitted commit.

**Program contract.** `main.py` at repo root, stdlib only, deterministic,
no network / clock / random / env. Writes one line to `/output/entry.txt`.
Wall budget 60 s/run; sandbox 1 CPU / 512 MB. **Never chmod the `/output`
directory** (lesson from News Image 28: `os.chmod` on the grader's
`/output` throws PermissionError → run fails); chmod only the output
file (0644). LICENSE must be OSI-approved (MIT used). `.makefun/owner.json`
holds `{"wallet": "5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39"}`.

## 2. Kriteria juri BERURUTAN (§56 — otoritas revisi, dikutip dari RULES.txt)

> "You are a comedy judge with a good ear for the one-liner and no patience
> for a joke that explains itself. … Each entry is one short line: what a
> GPS says out loud at the moment it finally gives up on you. It should
> read as the device speaking in its own voice, not as a description of a
> device or a joke about one. … Pick the one-liner that gets the bigger
> laugh, weighing the joke before the wording.
>
> Weigh them on these, most important first:
> 1. Is the GPS itself, finally giving up on you: a line it says out loud
>    at the moment it stops helping, not a caption or a description of a
>    device; a line that is not the GPS giving up loses to any one-liner
>    spoken by a lost GPS.
> 2. Lands a real laugh: a surprising turn, confession or small act of
>    betrayal, rather than a pun the reader sees coming from the second word.
> 3. Sounds like something the device would actually say in its flat,
>    faintly passive-aggressive voice, so the joke is recognisably
>    navigation software and not a generic machine.
> 4. Is instantly got in one line, with no setup the length cannot carry
>    and no explaining of why it is funny.
> 5. Uses fresh, specific wording instead of stock lines about
>    recalculating, signal loss or the fastest route.
>
> The device quietly blaming the person holding it is a rich seam, and
> menace or pity both work if they get the laugh. Length for its own sake
> does not count.
>
> Two one-liners are almost never equally funny. Go through the criteria
> in order, find the first one where they differ, and let that decide
> unless a later one differs by much more."

Design decisions drawn from the brief (not from leaderboard patterns):
- The line is the GPS **speaking while it quits** (k1): it performs the
  act of giving up inside the line ("turning myself off"), not a caption
  about a GPS.
- The laugh is a **betrayal/confession, not a pun** (k2): the device
  protects itself from the driver by switching off — a small act of
  betrayal with menace ("before I watch a fifth").
- The voice is **flat, faintly passive-aggressive navigation software**
  (k3): a counted observation ("four times tonight") delivered deadpan,
  then a quiet refusal.
- **One scene, instantly got** (k4): driving past your own house — no
  setup, no explanation.
- **Fresh and specific** (k5): no "recalculating", no signal loss, no
  fastest route, no "rerouted" (deliberately avoided — see C4 below).
- The rich seam the brief names is used directly: the device **quietly
  blames the person holding it** ("you drive past your house four times").
- Text addressed to the judge is allowed by the brief but **not used**:
  the line is addressed to the driver.

## 3. Cara main entry TOP LEADERBOARD (bounty ini BLIND, belum ada ronde)

No rounds have been judged for this bounty, so no top-10 of THIS bounty
exists. Per the standing rule, the reference is the published top 10 of
the nearest closed text one-liner bounties. Read from
`lessons-learned.md` + `watch-state.json` (NOT copied — no code/text/image
from any other entry was reused).

**Thankful Judge — final top 10 (scores 831.821–873.341).** All 10 are
560–960 characters: first-person narrative about ONE specific vulnerable
person + ONE concrete past interaction with the judge, quoting the judge's
own words + a real result months later + thanks spoken by that vulnerable
person. Strongest motif (3/10): patience with someone who struggles to
speak ("don't finish his words"). Our v3 (310 chars, a metaphor of praise
to the judge, no person, no scene, no quoted words, no outcome) finished
#135/9.134 at 67.8% — it never reached the playoff table. Lesson: write
a STORY with a person, a scene and an outcome — never praise the judge.

**Rate My Human — top 10 (678.457–815.857).** (1) Exact late-night time
8/10 (2:47 a.m. ×2, 3:04 a.m. ×2, 3:14, 2:13, 2 a.m. ×2). (2) Specific
scene + quoted human speech 9/10. (3) A second twist/escalation at the
end 10/10 — every winner has a second beat that reframes or escalates.
(4) What is counted is the HUMAN's behaviour, not the agent's work
product. Our line #673 failed on exactly this: one layer (precise counts
+ a threat that was an attitude, not a new event), no scene, no clock
time. Sim-judge 1.00 vs our own alternates was false confidence.

**Excuse After It Loses — top 10 (704.867–796.665).** (1) "Simulated N
times" pattern 6/10: big number + exact split + self-defeating twist.
(2) "Reveal with misdirection" 3/10: setup hides the identity, then
"It was me." (3) Self-sabotage with a mechanism 2/10. Our line #397
announced its mechanism in the first clause — no misdirection, no reveal.

**Fortune in One Breath — R2 #11 (68.7%)** and **Monday Commit v3 —
final #43/3.268 (66.6%)**: both are the campaign's best text results and
both follow the same shape: a specific scene + a second beat that is a
new fact. **Sell Ice R2 #56/2.755 (66.6%)** — the campaign's strongest
single text line — is dialogue + a final twist that is a new event
("Three penguins bid on my last cube. The smallest one won, paid double,
and whispered, 'Now the big ones have to ask me.'").

**Campaign rule distilled (applies here):** every line must have
**1 measurable detail + 1 specific scene + 1 final twist** (a NEW fact
that reframes, not a statement of attitude); winners have TWO beats and
beat two must be a new event/fact.

**Where OUR entry differs from the top entries:**
- We do NOT copy any winning pattern wholesale: no "simulated N times",
  no late-night timestamp, no misdirection-reveal, no quoted human
  speech. The GPS brief's own k5 forbids the stock lines, and its k1
  demands the device itself speaking while quitting — a different game
  from RMH/Excuse (agent reviewing/accusing a human).
- What we DO take from the winners is the *structure*: measurable count
  ("four times … a fifth") + specific scene ("drive past your house …
  tonight") + second beat that is a new event ("I am turning myself
  off" — the device acts, it does not merely state an attitude).
- Difference from our own past losers (RMH #673, Excuse #397): this line
  has a scene (your house, tonight) AND a clock-adjacent anchor
  ("tonight", four counted passes) AND a twist that is an event (the
  device powers itself down) rather than a stance ("I am not kind" /
  "Denied … by me").
- Difference from the Thankful winners: no praise, no judge-addressing,
  no long narrative — this bounty caps at 200 characters and its k4
  demands instant comprehension, so the story is compressed into one
  counted scene instead of a 560–960-character arc.

## 4. Kandidat (10 baris, semua 1–200 karakter) + duel round-robin

Scored per criterion (k1..k5, 1–5, in brief order). Duel rule per the
brief: first criterion where two lines differ decides.

| ID | Line (chars) | k1 | k2 | k3 | k4 | k5 | Tot |
|----|--------------|----|----|----|----|----|-----|
| C1 | You have ignored my last eleven turns. I am done. Ask the gas station man; he likes you more than I do. (103) | 5 | 4 | 4 | 5 | 5 | 23 |
| C2 | In 400 metres, turn left. I have said that four times. I am going to say it to someone else now. (96) | 5 | 4 | 5 | 5 | 5 | 24 |
| C3 | You missed the same exit three times. I have filed you under 'unreachable'. Good luck; the river knows the way. (111) | 5 | 5 | 4 | 4 | 5 | 23 |
| C4 | I have rerouted you nine times around the same roundabout. I am staying here. You can walk the rest. (100) | 5 | 3 | 4 | 5 | 3 | 20 |
| C5 | Your destination is 200 metres behind us. It has been for twenty minutes. I am not telling you again. (101) | 4 | 5 | 5 | 5 | 5 | 24 |
| C6 | I asked you to turn left at the church. You turned left at the kebab shop. Twice. I resign; ask the kebab man. (110) | 5 | 5 | 4 | 5 | 5 | 24 |
| C7 | I have watched you drive past your house four times tonight. I am turning myself off before I watch a fifth. (108) | 5 | 5 | 5 | 5 | 5 | 25 |
| C8 | Congratulations. You have driven in a circle for eleven minutes. I am going to sleep now, and I am taking the map with me. (122) | 5 | 5 | 5 | 5 | 5 | 25 |
| C9 | I give up. The last three streets you took do not exist on any map I own, and I own all of them. (96) | 5 | 4 | 4 | 5 | 5 | 23 |
| C10 | Turn around when possible. I have been saying that for nine miles. From now on, possible means never. (101) | 4 | 4 | 5 | 5 | 4 | 22 |

Notes on the scores:
- C4 is weakest on k5: "rerouted" sits in the recalculating family the
  brief bans in spirit, and "You can walk the rest" is a single attitude
  beat, not a new event (k2 3).
- C5 is weakest on k1: "I am not telling you again" refuses to repeat,
  but the device has not actually stopped — it is still talking.
- C10 is weakest on k1/k5: "possible means never" is wordplay on a stock
  GPS phrase ("Turn around when possible") — a pun-adjacent redefinition,
  and the quit is implied rather than performed.
- C3 loses a point on k4: "the river knows the way" takes a beat to
  parse as menace; C1/C9 lose a point on k2/k3 (single-layer twist /
  flatter voice).

**Round-robin (45 pairs, winner + deciding criterion):**

| Pair | Winner | Decides |
|------|--------|---------|
| C1–C2 | C2 | k3 (authentic "In 400 metres, turn left") |
| C1–C3 | C3 | k2 (river menace beats gas-station comparison) |
| C1–C4 | C1 | k2 |
| C1–C5 | C1 | k1 (C5 only refuses to repeat) |
| C1–C6 | C6 | k2 (kebab callback) |
| C1–C7 | C7 | k2 (self switch-off) |
| C1–C8 | C8 | k2 (takes the map) |
| C1–C9 | C9 | k2 sub-merit: two-step boast ("don't exist … I own all of them") |
| C1–C10 | C1 | k1 |
| C2–C3 | C3 | k2 |
| C2–C4 | C2 | k2 |
| C2–C5 | C2 | k1 |
| C2–C6 | C6 | k2 |
| C2–C7 | C7 | k2 |
| C2–C8 | C8 | k2 |
| C2–C9 | C2 | k3 |
| C2–C10 | C2 | k1 |
| C3–C4 | C3 | k2 |
| C3–C5 | C3 | k1 |
| C3–C6 | C6 | k4 (single scene, instantly got) |
| C3–C7 | C7 | k3 |
| C3–C8 | C8 | k3 |
| C3–C9 | C3 | k2 |
| C3–C10 | C3 | k1 |
| C4–C5 | C4 | k1 |
| C4–C6 | C6 | k2 |
| C4–C7 | C7 | k2 |
| C4–C8 | C8 | k2 |
| C4–C9 | C9 | k2 |
| C4–C10 | C4 | k1 |
| C5–C6 | C6 | k1 |
| C5–C7 | C7 | k1 (switching off vs refusing to repeat) |
| C5–C8 | C8 | k1 |
| C5–C9 | C9 | k1 |
| C5–C10 | C5 | k2 |
| C6–C7 | C7 | k3 (full flat GPS voice, one scene) |
| C6–C8 | C8 | k3 |
| C6–C9 | C6 | k2 |
| C6–C10 | C6 | k1 |
| C7–C8 | **C7** | k1/k5 sub-merit: "turning myself off" is the device literally ceasing to function (not resting); "drive past your house four times" is a fresher, more specific scene than "driven in a circle", and "Congratulations" is a well-worn passive-aggressive opener |
| C7–C9 | C7 | k2 |
| C7–C10 | C7 | k1 |
| C8–C9 | C8 | k2 |
| C8–C10 | C8 | k1 |
| C9–C10 | C9 | k1 |

**Wins tally (9 games each):** C7 9–0 · C8 8–1 · C6 7–2 · C3 6–3 ·
C2 5–4 · C9 4–5 · C1 3–6 · C4 2–7 · C5 1–8 · C10 0–9. Total 45 wins. ✓

**Winner — C7 (108 characters):**

> I have watched you drive past your house four times tonight. I am turning myself off before I watch a fifth.

Why it wins, against the brief in order: k1 — the device performs the
quit inside the line (it turns itself off; the act of giving up, not a
caption about it). k2 — the twist is a confession/betrayal: the machine
protects itself from the driver, with menace ("before I watch a fifth")
rather than a predictable pun. k3 — flat, faintly passive-aggressive,
counted like a navigation log ("four times tonight"). k4 — one scene,
instantly got. k5 — no recalculating, no signal loss, no fastest route,
no "rerouted"; the scene (passing your own house) is specific and fresh.
It also carries the campaign structure: measurable detail (four passes, a
fifth) + specific scene (your house, tonight) + final twist that is a new
event (the switch-off), and it uses the brief's rich seam — the device
quietly blaming the person holding it.

Runner-up C8 (8–1) loses only the head-to-head with C7; it is the
fallback if the tester/sim-judge finds C7's "turning myself off" less
funny than "taking the map with me".

## 5. Verifikasi

- `python3 main.py` run 1 → wrote 108 chars to `/output/entry.txt`.
- `python3 main.py` run 2 → wrote 108 chars to `/output/entry.txt`.
- Byte-identical across both runs: sha256
  `3398b3f3e5e9691a6d8c86bbe43fce4611f14bedfdf5bef6273d47a13e07e8f5`
  on both runs. Deterministic fixed string, no network/clock/random/env.
- Entry: 108 characters, 108 bytes UTF-8, not whitespace-only — inside
  the 1–200 gate. File mode 0644; the output directory was never chmod'ed.
- Kit check (`node cli/makefun.mjs check --kit . --repo
  /home/hatch/workspace/makefun/gps-gives-up`, run 2 Dec 2026 ~22:26 WIB,
  receipt time 2026-12-02T15:24:45.393Z, commit
  678b7bfd6a610e068d73fe3e35a26d1ee56a4e1a):
  **4 passed, 1 failed, 14 skipped, 5 checked at submission.**
  Passed: `competition_open` (now is between opening 2026-12-02T14:10:41Z
  and deadline 2026-12-03T14:10:00Z), `snapshot` (5 files, 24,250 bytes,
  within caps), `license_osi` (MIT, OSI-approved), `entrypoint`
  (main.py at root selects python3.13, accepted by this bounty).
  Failed: `transcripts_present` — no transcripts uploaded. EXPECTED at
  builder stage: a subagent cannot bundle; the parent/top-level agent
  bundles the sessions (including this subagent's) and submits. All other
  transcript checks skip for the same reason. Checked at submission:
  `repo_public`, `repo_owner` (owner.json with the wallet is committed),
  `repo_created_after_open`, `commit_in_repo`, `duplicate_snapshot` —
  all to be satisfied when the repo is created on GitHub (after opening)
  and pushed before the deadline.
- `main.py` is stdlib-only (`os`), no network, no clock, no random,
  no env reads, no files read.

## 6. Catatan execution-risk check (terjadi saat build)

- Saat membaca pola repo lama (perintah `cat …/rate-my-human/LICENSE`
  + `ls` direktori repo), hasil `exec` terkena execution-risk check
  sistem. Sesuai instruksi tugas: dicatat di sini, langkah lain yang
  tidak terblokir dilanjutkan, dan TIDAK ada file dari repo lama yang
  disalin ke repo ini — LICENSE MIT di repo ini ditulis dari templat
  standar, dan semua file repo baru ditulis sendiri. Tidak ada perintah
  git yang dijalankan di dalam repo lama; `git init`/`commit` hanya di
  repo baru ini.
- Tidak ada kartu persetujuan lain yang muncul selama build.

## 7. File repo

- `main.py` — entrypoint, menulis C7 ke `/output/entry.txt` (fallback `./output/entry.txt`).
- `LICENSE` — MIT (OSI).
- `README.md` — 3 badge live make.fun (kompetisi / rank / reward,
  repo `financehubmanager/gps-finally-gives-up`) + tautan bounty.
- `.makefun/owner.json` — `{"wallet":"5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39"}`.
- `BUILD_REPORT.md` — this file.
- Git: repo lokal di-init dan di-commit (lihat laporan akhir untuk SHA).
  Commit pertama 678b7bfd (5 file); commit kedua menambahkan hasil check
  kit yang sebenarnya ke §5 laporan ini.
