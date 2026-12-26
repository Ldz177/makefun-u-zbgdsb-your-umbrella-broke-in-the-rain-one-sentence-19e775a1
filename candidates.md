# Candidate tournament

Brief: one sentence, 200 characters or fewer, the umbrella's own shameless
excuse — specific everyday detail (gust, puddle, the meeting), almost
reasonable logic, punchline in the last clause. Generic jokes and
multi-sentence entries are penalized; the field is full of resignation jokes,
so that framing was avoided except as a straw candidate.

Method (per makefun-winners.md): 40 candidates in `candidates.txt`
(4 angles × 10: emotional motive, concrete time/number, named prop, identity
twist), screened with `oneline_score.py`, bottom half cut, then pairwise
elimination 16 → 8 → 4 → final 2. Winner target: 90–165 bytes, a number or
clock time, one concrete prop, emotional twist in the last clause; smaller
bytes win ties.

## Screening

`oneline_score.py` ranked 11 candidates at 70 (length in range, number,
clock time, pivot punctuation, dense wording), 6 more at 63–64, and the rest
at 60 or below. The bottom half (score ≤ 44: hallway romance, sky-crying,
cousin loan, white shirt, bakery, coffee hands, satellite dish, torn seam,
sword knight, elevator button, public resignation, portable roof, kite) was
cut for missing numbers/times, generic sentiment, or resignation framing.
Sixteen seeds were taken from the top 20, dropping four high scorers whose
joke was already covered by a stronger twin (basic physics vs. warranty;
revolving door vs. cheap date; nobody applauds vs. weather app; puddle/gust/
meeting triple vs. cheap date).

## Round of 16 → 8

1. Cheap date (100 drizzles, 8:47, 9:00 meeting, ribs) beats spare-tire
   backup plan — both emotional, but cheap date carries two clock times and
   the meeting the brief asks for.
2. Warranty legally ended (ribs rated for 100 drizzles, office puddle) beats
   forecast statistic — warranty is the more almost-reasonable excuse;
   the 20-percent line blames the owner without excusing the umbrella.
3. Beach parasol in witness protection beats folding chair for rain — both
   identity twists; witness protection gives the gust a motive (blowing a
   cover), the chair is a static metaphor.
4. Cocktail umbrella promoted to storm duty beats family heirloom — promotion
   without training or benefits is a workplace excuse a judge grasps
   instantly; heirloom/emotional damage is vaguer.
5. Ribs voted 8 to 0 beats 214 bus stops and fencing — the vote is a tighter
   punchline; the bus-stop list is detail without a turn.
6. Declined to cosign the flooded shortcut beats soup-and-laptop sprint —
   cosigning is shamelessly reasonable; soup is scenery.
7. $6 canopy giving testimony beats performed exactly to budget — same $6
   prop, testimony has the sharper last clause.
8. Dry-cleaned suit / damp you beats soaked for love — a named prop and a
   boss-facing consequence beat a warm sentiment (funny beats warm).

## Quarterfinals 8 → 4

1. Cheap date beats ribs voted 8 to 0 — democracy is funny but abstract;
   cheap date lands an emotional insult with the meeting attached.
2. Warranty beats declined to cosign — warranty uses the brief's own setup
   (a hundred drizzles, one real storm) as its legal defence.
3. Beach parasol beats $6 testimony — witness protection is the fresher
   identity twist in a field of budget/warranty excuses.
4. Cocktail umbrella beats dry-cleaned suit — the suit line's punchline is
   about the owner; the cocktail line excuses the umbrella itself, which is
   the assignment.

## Semifinals 4 → 2

1. Warranty beats cheap date — cheap date is the most complete on features
   but 158 bytes and its last clause explains a feeling; warranty's
   "legally ended" is a colder, more shameless punchline at 139 bytes.
2. Beach parasol beats cocktail umbrella — both identity twists; parasol
   adds the gust and a cover to blow, cocktail adds only workplace terms.
   Parasol is also shorter (126 vs. 131 bytes).

## Final 2

- Warranty: "My ribs were rated for 100 drizzles, not one sideways storm at
  8:47, and the puddle outside your office is where my warranty legally
  ended." (139 bytes)
- Parasol: "I am actually a beach parasol in witness protection, and one
  honest gust at 8:47 was enough to blow my cover and your meeting."
  (126 bytes)

Parasol wins on novelty against a field saturated with warranty, budget,
and resignation excuses, and on bytes. Its one gap versus the brief is the
meeting detail, so the improver pass adds the meeting time; warranty's gap
(no emotional twist, a crowded excuse family) cannot be fixed by editing.

## Improver pass (cut ~10% / fix gaps, keep detail)

- Parasol + meeting time: "I am actually a beach parasol in witness
  protection, and one honest gust at 8:47 was enough to blow my cover and
  your 9:00 meeting." — adds the brief's meeting at +5 bytes, still well
  inside 90–165.
- Shorter cut tried: "I'm a beach parasol in witness protection, and one
  honest gust at 8:47 blew my cover and your 9:00 meeting." (116 bytes) —
  rejected: "I am actually" is the shameless confession beat, and "was
  enough to blow" keeps the almost-reasonable causality; cutting them
  flattens the excuse into a statement.
- Warranty shortened tried for comparison: "My ribs were rated for 100
  drizzles, not a sideways storm at 8:47, so my warranty ended in the
  office puddle." (113 bytes) — cleaner but loses "legally", its best word,
  and stays in the crowded warranty family.

Final: the parasol line with the 9:00 meeting. One sentence, first person,
clock times (8:47, 9:00), concrete props (beach parasol, gust, meeting),
identity-twist punchline in the last clause.

## Verification

`python3 main.py` run twice: identical single line both times, 131
characters / 131 bytes (inside the 90–165 winner band, under the 200-char
cap), exactly one full stop, no title, list, or trailing explanation.

## Challenger round (improver)

Incumbent (131 bytes): "I am actually a beach parasol in witness
protection, and one honest gust at 8:47 was enough to blow my cover and
your 9:00 meeting." Scored on premise novelty vs. the resignation/warranty
field, specificity, shameless almost-reasonable logic, punchline landing,
bytes (90–165, smaller wins ties), one sentence, and number/time + prop +
identity-twist tail.

Tightened versions of the incumbent:

1. "I am actually a beach parasol in witness protection; one honest gust
   at 8:47 blew my cover and your 9:00 meeting." (113 bytes) — keeps the
   confession beat ("I am actually"), the honest gust, both clock times,
   the meeting, and the cover pun; only "and … was enough to blow" becomes
   "; … blew". ~14% shorter with zero detail lost, and the direct verb
   lands the punchline harder. Unlike the earlier rejected 116-byte cut,
   nothing thematic is sacrificed.
2. "I am actually a striped beach parasol in witness protection, and one
   gust at 8:47 blew my cover and your 9:00 meeting." (118 bytes) — adds a
   visual prop detail but spends it by dropping "honest", whose
   honest-gust/blown-cover contrast is worth more than stripes.
3. "I am actually a beach parasol in witness protection, relocated from
   Miami in March, and one gust at 8:47 blew my cover and your 9:00
   meeting." (141 bytes) — extra specificity, but Miami/March never pays
   off and it delays the gust; detail density only helps when it loads the
   punchline.
4. "My handler said never open in wind, but your 9:00 meeting mattered
   more, so the 8:47 gust blew this beach parasol's witness-protection
   cover." (141 bytes) — reveal-last structure is tempting, but it trades
   the first-person confession for a distancing "this beach parasol" and
   costs 28 bytes over challenger 1.
5. "I am actually a beach parasol in witness protection, my handler warned
   me about gusts, and the 8:47 one blew my cover and your 9:00 meeting."
   (140 bytes) — handler is a good prop, but the warning only restates the
   premise; longer and flatter than challenger 1.

Wholly different premises:

6. "You checked the weather app 3 times and me never, so at 8:47 I let one
   gust swipe left on your 9:00 meeting." (108 bytes) — shortest and
   specific, but dating-app swipe is a generic joke family, the gust's
   logic is thin, and there is no identity/emotional twist in the tail.
7. "After 100 drizzles as your unpaid opening act, at 8:47 I took my one
   gust of applause, bowed inside-out, and let your 9:00 meeting close the
   show." (146 bytes) — vivid and the best new premise, but it drifts into
   the saturated workplace/resignation family, "gust of applause" strains,
   and it is 33 bytes longer for no sharper punchline.
8. "You only text me when it rains, so at 8:47 I did what every blocked ex
   does before a 9:00 meeting: I showed up bent and made it your problem."
   (141 bytes) — shameless and specific, but the blocked-ex frame is a
   stock relationship joke and "made it your problem" explains rather than
   twists.
9. "One gust at 8:47 offered me a promotion to kite, and after 100 drizzles
   under your grip, I accepted before your 9:00 meeting could
   counteroffer." (144 bytes) — kite identity already appeared in the pool
   and promotion/counteroffer is workplace framing again.
10. "This was a staged accident for the insurance, and the puddle at 8:47
    has already agreed to testify before your 9:00 meeting." (124 bytes) —
    shameless, but insurance/testify sits next to the crowded
    warranty/legal excuse family the incumbent was chosen to escape.
11. "My therapist said set boundaries, so at 8:47, after 100 drizzles of
    people-pleasing, I let one gust introduce your 9:00 meeting to the
    real, damp you." (150 bytes) — therapy/boundaries is a well-worn frame
    and the longest challenger; the tail is about the owner, not the
    umbrella's excuse.

Verdict: challenger 1 clearly beats the incumbent — identical premise,
specificity, logic, and punchline at 113 vs. 131 bytes, inside the 90–165
band, one sentence, two clock times, concrete props (beach parasol, gust,
meeting), identity-twist tail. No new premise beat the witness-protection
confession on novelty. `main.py` updated to challenger 1; verified with two
identical single-line runs of `python3 main.py` (113 bytes).
