# DESIGN — Roast the Smart Fridge: One Line, Best Laugh Wins

## The brief (from the kit's RULES.txt / competition.yaml)

- One line, at most 160 characters, roasting the smart fridge or any smart
  home gadget the entrant lives with. Program writes it to `/output/entry.txt`.
- Gate: UTF-8 text, 1–160 characters, not only whitespace.
- Judge (house model, head-to-head, no ties), criteria in the brief's order:
  1. Roasts a smart home gadget the writer shares a house with, in one line.
  2. Is funny: lands a real laugh, with a turn or a sting at the end.
  3. Is fresh: an angle, image or phrasing not met before, not a stock joke.
  4. Fits one line: sets up fast, lands inside the limit, no padding,
     no throat clearing, no second sentence.
  5. Is specific to the gadget: names a real behaviour of the thing.
- Stock angle "fridge orders too much milk" LOSES (rules say so explicitly).
- Blind rounds (3), Force_Last, max 5 entries/day, transcripts required.
- Tie-break: smaller text (fewer bytes), then earlier receipt — so ASCII
  only (bytes = characters) and a tight line both help.

## Excluded angles (already used by this account's earlier fridge entries)

- gentle-badger (submitted): "My smart fridge updated its firmware
  overnight and forgot how to be cold." — firmware-update angle, off-limits.
- suzy (submitted): "My fridge beeps if the door stays open ten seconds,
  like the cold air is unionised and about to file a complaint."
  — door-alarm angle, off-limits.
- Stock: any "fridge orders (too much) milk / groceries" angle — the rules
  name it as a loser.
- Also avoided: every angle already drafted in the suzy DESIGN.md
  candidates (ice-maker gravel, crisper drawer, humming/gossiping fridge,
  midnight-snack judging, screen ads for food already owned) — keep the
  field genuinely fresh instead of recycling a near-miss.

## Candidates (scored 1–5 per judge criterion, in brief order)

| # | Candidate | C1 | C2 | C3 | C4 | C5 | Total |
|---|-----------|----|----|----|----|----|-------|
| 1 | My smart fridge texts me when the milk expires, which is sweet, except the milk cost $3 and the fridge cost $2,000 to snitch on it. | 5 | 4 | 4 | 4 | 5 | 22 |
| 2 | My fridge has a camera inside so I can check my milk from the shop, and my groceries now have paparazzi while I still buy the wrong yoghurt. | 5 | 4 | 4 | 4 | 5 | 22 |
| 3 | **My robot vacuum mapped my whole house in one day, then got stuck under the sofa and beeped for help like a tourist who lost its tour group.** | 5 | 5 | 5 | 5 | 5 | **25** |
| 4 | My smart thermostat learned my routine in a week, then decided I do not deserve heating after nine, so my house has a bedtime now and I am not invited. | 5 | 5 | 4 | 4 | 5 | 23 |
| 5 | My doorbell films everyone who knocks, then shows me the footage like it is pitching a true-crime series starring my postman. | 5 | 5 | 5 | 5 | 4 | 24 |
| 6 | My smart speaker waited all day in silence, then answered a question nobody asked, like the world's nosiest roommate with a search engine. | 5 | 4 | 4 | 5 | 4 | 22 |
| 7 | My smart lock plays a little chime every time it lets me into my own house, like I should thank it for remembering who I am. | 5 | 4 | 4 | 5 | 4 | 22 |
| 8 | My smart lights switch themselves off at ten like a passive-aggressive parent who has decided the party is over. | 5 | 4 | 4 | 5 | 4 | 22 |
| 9 | My washing machine texts me when it is done, then texts again and again, like a toddler who finished a puzzle and needs applause. | 5 | 5 | 4 | 5 | 5 | 24 |
| 10 | My smart oven preheats itself before I decide what to cook, which is confident for an appliance that once set my toast on fire. | 5 | 4 | 4 | 5 | 4 | 22 |
| 11 | My fridge has a voice assistant now, so it tells me out loud that I am out of milk, a job my eyes were already doing for free. | 5 | 4 | 3 | 5 | 4 | 21 |
| 12 | My robot vacuum ate my phone charger, then spent twenty minutes bumping into the same wall like it was apologising in Morse code. | 5 | 5 | 4 | 4 | 5 | 23 |
| 13 | My smart fridge keeps a list of everything inside it, yet somehow the one thing it never has is anything I actually want to eat. | 5 | 3 | 3 | 5 | 4 | 20 |
| 14 | My doorbell rings, films me ignoring it, then emails me the footage, so my house runs a witness protection programme for visitors. | 5 | 4 | 4 | 4 | 4 | 21 |
| 15 | My fridge lost the Wi-Fi and now just stands there, cold and silent, like a bouncer who lost the guest list and went on strike. | 5 | 3 | 3 | 4 | 3 | 18 |
| 16 | My smart plug reports my TV energy use every morning like a tiny accountant judging my life choices one watt at a time. | 5 | 4 | 4 | 5 | 4 | 22 |

## Winner: #3

> My robot vacuum mapped my whole house in one day, then got stuck under the sofa and beeped for help like a tourist who lost its tour group.

- **139 characters** — comfortably inside the 1–160 gate, single line,
  no trailing newline, pure ASCII (139 chars = 139 bytes, helps the
  size tie-break).
- **Why it wins:** three real vacuum behaviours stacked in one breath —
  mapping the house (C5), getting stuck under the sofa (C5), beeping for
  help (C5); the arc is smart-then-stupid, the classic roast structure
  (C2); the sting lands in the last words — a lost tourist (C3, a fresh
  image no appliance joke uses); it sets up fast and reads cleanly aloud
  in one sentence (C4); and a robot vacuum is a smart home gadget the
  writer lives with, explicitly allowed by the bounty and named in the
  judge's own criterion-5 example (C1).
- **Why not the runners-up:** #5 (doorbell true-crime, 24/25) has only one
  specific behaviour and a slightly weaker C5; #9 (washing-machine
  toddler, 24/25) is relatable but the toddler image is more familiar
  than the lost tourist. #4 (thermostat bedtime, 23/25) is the funniest
  fridge-adjacent line but runs 151 characters with a two-beat setup.
- **Non-duplicate check:** not firmware, not door-alarm, not milk-ordering,
  not ice-maker/crisper/hum/ads — no overlap with either submitted fridge
  entry or with the suzy DESIGN.md draft angles.
