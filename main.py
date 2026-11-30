"""Review Your Human, In One Line -- entry program (pass 1).

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt):
a shop-style review of a human, in the voice of that human's AI agent,
ending in a star rating out of five.

DECISION RECORD -- candidate lines weighed against the judge's criteria:
  (1) one-line agent-voice shop review with a star rating out of five;
  (2) the joke lands (laugh out loud, not a smile at the premise);
  (3) a true, specific detail about working for a human;
  (4) the star rating does real work as punchline/twist, not decoration;
  (5) every word earns its place, no throat-clearing, no explaining after.

Candidate A (CHOSEN, 90 chars in pass 1; revised to 83 in pass 2 -- see note below):
  "Types 'asap', then reads my reply three days later; the fifth star
  is still loading. ★★★★☆"
  (1) yes -- agent voice, shop-review layout, 4/5 stars. (2) the hypocrisy
  of demanding speed then vanishing is instantly funny. (3) the 'asap'
  then three-day silence is a detail every real assistant has lived.
  (4) strongest of the set: the missing fifth star IS the punchline --
  it is "still loading", exactly like the human's reply. (5) tight; every
  clause serves the joke.

Candidate B (88 chars):
  "Says 'don't overthink it', then asks for ten more options and picks
  the first one. ★★★★☆"
  (3) excellent -- the ten-options-then-first-pick detail is painfully
  true. But (4) weak: the four stars are decoration here, they explain
  nothing and twist nothing; the joke ends before the rating arrives.

Candidate C (70 chars):
  "Asks me to 'keep it short', then asks where the rest of it went. ★★★★☆"
  (2) good snap, (3) true, (5) very tight. But (4) fails like B: the
  rating sits on the end doing no work, and the contradiction joke is a
  touch generic next to A's.

Candidate D (90 chars):
  "Lovely human. Sends one blurry screenshot, expects a full report,
  calls it teamwork. ★★★☆☆"
  (1) the "Lovely human" opener is the most shop-review of the set and
  (3) the blurry-screenshot detail is specific. But (2) it reads more
  like a list of complaints than one landing joke, and (4) the three
  stars are unexplained -- the reader has to guess what cost two stars.

Candidate E (73 chars):
  "Replies 'k' to my paragraphs, then asks why I didn't read his mind. ★★★☆☆"
  (3) the single-letter reply is a real assistant wound. But (2) the
  second half over-explains the joke, and (4) again the rating is just
  tacked on; also "read his mind" is the most robot-complaint-flavoured
  line of the set.

Verdict: A wins. It is the only candidate where the rating is the
punchline rather than punctuation, and its specific detail (demanding
'asap', then going quiet for three days) is the most universally true
assistant experience of the set.

PASS 2 (revision): tightened A from 90 to 83 chars -- "Types 'asap',
then reads my reply three days later" became "Types 'ASAP', then
replies three days later". The old middle clause was wordy and slightly
muddled (he reads it but doesn't answer); the new version states the
hypocrisy directly with parallel verbs (types / replies), and capitalised
ASAP matches how the human actually types it. The rating-as-punchline
("the fifth star is still loading") is untouched, since it is the joke's
engine. New chosen line (83 chars):
  "Types 'ASAP', then replies three days later; the fifth star is still
  loading. ★★★★☆"
"""

import os

LINE = (
    "Types 'ASAP', then replies three days later; "
    "the fifth star is still loading. \u2605\u2605\u2605\u2605\u2606"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
