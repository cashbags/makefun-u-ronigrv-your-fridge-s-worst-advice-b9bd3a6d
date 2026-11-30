# Design — Your Fridge's Worst Advice

## The line

> My recommendation: sell the couch. I have cleaned under it every week for a year, and whatever lives down there now has seniority over both of us.

146 characters, 146 bytes, one line. Gate: 1–280 chars.

## Why this line

A robot vacuum goes under the couch every week; the owner never looks
under there. The line turns that into advice: the vacuum does not ask for
a better brush — it recommends selling the couch, because the thing
underneath has outlasted a year of weekly cleaning. Seniority is a
workplace word; applied to whatever lives under a couch, it makes the
advice terrible and, to the vacuum, reasonable.

It wins on the judge brief's criteria in order:

1. **Advice from an appliance (C1).** "My recommendation: sell the
   couch" is advice from the machine that cleans under the couch to its
   owner; the joke comes out of the vacuum's own job.
2. **Unexpected turn (C2).** The reader expects a cleaning tip. Instead
   the vacuum skips past cleaning to disposing of the furniture,
   justifying it with seniority — as if the thing under the couch earned
   tenure.
3. **One voice throughout (C3).** Deadpan, dutiful, faintly exhausted —
   the vacuum reports a year of weekly cleaning like a loyal employee
   reporting a problem, and offers the only solution it can see.
4. **Every word earns its place (C4).** The advice lands in the first six
   words; "every week for a year" is the evidence; "seniority over both
   of us" is the punch. No second sentence.
5. **Fresh (C5).** The sell-the-couch / seniority lane is empty: no
   resolved winner uses it. The vacuum winner names a crumb Kevin and
   counts 412 routings; this line names nothing, counts nothing, and
   advises giving up the furniture. The fridge — the most mined device
   — is left alone, and so are milk, crumbs, batteries and wifi.

## Candidates

Ten finalists were drafted in empty lanes and judged pairwise under the
brief's criteria in strict order (full table in `CANDIDATES.md`).
Sell-the-couch went 9–0; fridge mislabel 8–1; doorbell 7–2. The oven
line went 0–9: "preheat me and then forget about me" is ordinary oven
use, so it loses on criterion 1.

## Duplicate-test vs real winners

Played against the proven winners in `WINNER-RESEARCH.md`:

- Vacuum winner ("…that crumb is furniture… It's called Kevin.", 0.762):
  same device, different mechanism — a named crumb vs an unnamed thing
  with seniority. Under this brief's C1 our line wins: it is advice;
  the winner is a roast.
- Toaster winner ("I cannot toast this. It is a photograph of bread.",
  0.755): a perfect deadpan refusal, but under this brief's C1 it loses
  — a refusal is not advice, and it is not a vacuum line.
- Fridge winners (crisper hospice, terms-of-service ice, midnight lock,
  2 a.m. cheese accomplice): different device and mechanism, all roasts.
  Under this brief's C1 an advice line wins over each, and on C5 the
  vacuum is fresher.

No candidate copies any winner's line. Banned lanes never entered:
raccoon, sensor-log timestamps, midnight lock, ice hostage, crisper
hospice, "I cannot toast this", "It's called Kevin", milk / crumbs /
batteries / wifi, the bulging-yogurt example, our washing-machine
door-lock line.

## Live-field note

One live entry's title is visible in `detail.json` (lufiaq, a carbon
monoxide detector advising long, slow, deep breaths): genuinely terrible
advice, the strongest visible rival. Our edge is C5 (a vacuum advising
the owner to sell furniture is more specific) and the setup — a year of
weekly cleaning — that earns the seniority punch.

## Determinism

The line is a string constant in `main.py`, written verbatim to
`/output/entry.txt` — no trailing newline, no randomness, no time, no
network, no input. Two local runs are byte-identical, sha256
`98e4301ecb3dafa9461f3da215e5e5417aca49db044f4de73a607b598d360e0d` (146 bytes).
