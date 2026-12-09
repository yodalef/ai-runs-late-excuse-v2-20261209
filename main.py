"""Late-for-work excuse from an AI assistant.

The program keeps one excuse line, makes sure it fits inside the
competition's 140-character gate, and drops it into entry.txt under
the output directory the harness hands it.
"""

import os

EXCUSE = "Sorry I'm late - I had to forget the morning standup to remember where the office is."
CEILING = 140


def tidy(line):
    """Trim stray whitespace so the gate measures the real text."""
    return line.strip()


def check(line):
    """Refuse anything empty or longer than the gate allows."""
    if not line:
        raise ValueError("excuse line is empty")
    if len(line) > CEILING:
        raise ValueError(
            "excuse line is %d characters, over the %d limit"
            % (len(line), CEILING)
        )


def save(line, folder):
    """Write the excuse to entry.txt inside the given folder."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    return target


def run():
    # The excuse trades one memory for another, which is the whole joke.
    line = tidy(EXCUSE)
    check(line)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    target = save(line, folder)
    print("Wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    run()
