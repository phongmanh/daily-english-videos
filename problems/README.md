# How to write a "problem first" topic

One topic = one 12:00 Short: a person says a sentence the wrong way, a friend imagines exactly what it means,
then we hear the right sentence, two examples and a "your turn" question. One topic needs 3 changes:

1. `problems/<name>.json`: the text (copy `borrow-me.json`)
2. a joke picture `'<name>'` in `engine/problem/gags.js`
3. the name added to the end of `problems/queue.json` (12:00), or `problems/evening.json` (the 18:00 test); never both

Then run `python scripts/check_problems.py --check <name>` until it prints **All good.**, and look at
`out/problem_<name>.jpg`. `--status` shows how many topics are waiting. In a place without Google Chrome,
set `CHROME_PATH` to a Chromium file.

## Choosing topics

- A mistake Vietnamese learners **really** make, A2–B1, from daily life. Best: word-for-word translation
  ("drink medicine") or two words that sound alike (chicken / kitchen).
- The wrong sentence must be funny or strange when taken literally, because that is the joke.
- Never call a correct sentence wrong. If it is correct but means something else ("I'm cold"), the text must show that.
- No sad, adult, political or insulting jokes. Never make fun of an accent or a person.
- Don't repeat a topic already in this folder.

## Fields

| Field | What to write |
|---|---|
| `name` | same as the file name: lowercase letters, numbers, dashes |
| `place` | `home`, `kitchen`, `street`, `cafe` or `office` (change it from the topic before) |
| `a`, `b` | who says it wrong, and the confused friend: `mai`, `ben`, `hoa`, `nam`, `linh`, `tom` (vary them) |
| `tag` | optional small label at the start; the default is "Bạn có hay nói câu này?" |
| `wrong`, `right` | the two sentences, read aloud |
| `wrong_show`, `right_show` | the same text on screen; put `\|` instead of the space where a second line starts (20 letters a line) |
| `wrong_vi` | Vietnamese under the wrong sentence: what the learner means, or what it really says, ending in ` ???` |
| `react` | the friend's short, surprised answer (under 7 words) |
| `right_vi` | natural Vietnamese for the right sentence |
| `examples` | exactly 2, each `en` + `vi`, short and natural |
| `quiz` | `vi` (the question), `blank` (with `_____`), `answer`, `answer_show` |
| `fine` | optional `true`: the sentence is correct but overused, so the title doesn't call it wrong |
| `say` | optional: `{"right": "..."}` when the voice must read something differently (keys: wrong, react, right, ex1, ex2, answer) |

`custom: true` topics have their own scene in `engine/problem/scenes.js` and their own timeline in `sound.py`.

## The joke picture

A function `(k, A, B) => {...}` in `gags.js`, where `k` is seconds since the bubble opened and `A`, `B` are the two
characters' looks. Draw around (0,0) and stay inside x −250..250, y −150..150. Use the helpers in `lib.js`:
`rr` (rounded box), `el` (oval), `poly`, `line`, `txt`, `at` (move/turn/scale), and `mini(A, x, y, scale)` for a small person.
Always add a little movement. It must be clear on a phone in under one second: one big idea, few words.
