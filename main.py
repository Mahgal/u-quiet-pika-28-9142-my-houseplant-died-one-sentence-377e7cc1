"""My Houseplant Died, One Sentence: Its Funniest Excuse.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
200 characters, one sentence, no links or personal details.
The judge compares excuses two at a time and keeps the
funniest; the brief rewards a guilty, silent plant pleading
its case as a petty, wounded or absurdly dignified comedian.

How the sentence was built:
- It opens with a denial nobody asked for. "I didn't die of
  thirst" is the plant clearing its name before it has even
  been accused, which is exactly how guilt sounds.
- The real cause is dignity, not water. A plant dying of
  wounded pride while its owner is on holiday is the absurd
  register the brief asks for, and it flips the blame onto
  the owner's choice of plant-sitter.
- The neighbour is the specific remembered detail: she did
  water it, dutifully, while unloading her divorce on it.
  The plant was not neglected; it was trapped in a
  conversation it could not leave, because it is a plant.
- The cactus is the closing witness. Even the one housemate
  famous for thriving on neglect coped better, which makes
  the speaker the most dramatic organism in the flat.

The program writes the sentence deterministically;
--selftest audits the gate length and the beats.
"""

import os
import sys

TEXT = (
    "I didn't die of thirst; I died of dignity — you left me "
    "with a neighbour who watered me while telling me about "
    "her divorce, and honestly the cactus coped better."
)

LIMIT = 200


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean line")
    if text.count(".") != 1 or not text.endswith("."):
        problems.append("must be exactly one sentence")
    beats = {
        "the denial": text.startswith("I didn't die of thirst;"),
        "the dignity": "died of dignity" in text,
        "the neighbour": "neighbour who watered me" in text,
        "the divorce": "her divorce" in text,
        "the cactus witness": text.endswith("the cactus coped better."),
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    # Second pass: the plea must escalate in order — denial,
    # dignity, neighbour, divorce, cactus — so the witness
    # lands last and nothing follows the verdict.
    order = [text.find(word) for word in
             ("thirst", "dignity", "neighbour", "divorce", "cactus")]
    if order != sorted(order) or -1 in order:
        problems.append("beats must escalate denial to cactus")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
