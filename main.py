from pathlib import Path

# A small kept thing, written out exactly the same way every time.

POEM = """Between oat milk and the wifi code,
my phone still keeps your name:
"Train's late. Don't wait up.
Save me the corner piece."

Three upgrades have carried it over,
faithful as a dog with a shoe.
It surfaces when I search for soup --
bright, patient, beginning again.

Your number belongs to a plumber now.
He texted once: Wrong house, mate.
Still, at 11:47, I open the draft
and watch the cursor's small white pulse --

then lock the screen on its mercy:
a train still coming, your light still on,
the corner piece still saved.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
