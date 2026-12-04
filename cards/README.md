# Word upgrade cards (Facebook photo posts)

One photo post a day at 07:00 Vietnam time (`.github/workflows/photo-card.yml`). It uses the card of
**yesterday's word of the day** (the `card` field in `words/<word>.json`, see `words/README.md`), with
that word highlighted and a link to its video. When that word has no card, the next card in
`cards/cards.json` (the backup list) goes out instead. Already posted cards are in `state/cards_posted.json`.

## One card

```json
{"base": "tired", "base_vi": "mệt", "base_strength": 2,
 "fits": "After the long trip, I felt ___.",
 "words": [
  {"word": "worn out",  "vi": "mệt rã rời", "level": "casual",   "strength": 4},
  {"word": "exhausted", "vi": "kiệt sức",   "level": "everyday", "strength": 5},
  {"word": "fatigued",  "vi": "mệt mỏi",    "level": "formal",   "strength": 4}]}
```

| Field | What to write |
|---|---|
| `base` | a plain, very common word learners overuse (tired, happy, big…) |
| `base_vi` | its short Vietnamese meaning |
| `base_strength`, `strength` | 1–5: how strong the meaning is (chilly 1, cold 2, freezing 5) |
| `level` | `casual` (friends, chat), `everyday` (safe anywhere), `formal` (writing, work) |
| `fits` | one short sentence with `___` where every word on the card fits |
| `show` | optional: which word goes in the sentence on the card (default: the strongest) |

## The rule that matters: every word must really mean the same thing

Read `fits` with each word in the blank. Every sentence must sound natural **and** keep the meaning
of the base word. If one only works in another sentence, it is not a synonym for this card.
Example of a mistake: *drowsy* is not "tired" (it means sleepy), so it can't go on the "tired" card.

Then run `python scripts/check_cards.py` (it prints all the fit sentences and draws every card into
`out/cards/`) and look at the pictures.
