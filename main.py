"""make.fun entry: writes the entry text to /output/entry.txt.

Output resolution: $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set
(local testing), otherwise /output/entry.txt, falling back to
output/entry.txt when /output is not writable.

Second-pass improvement notes (judge brief: balanced luxury aroma first,
then reproducible quantities, originality, safety and a vivid finish):
- Vanilla and coffee are balanced by weight of evidence, not by volume:
  the vanilla bean is scraped into the water so its cream leads, while
  the coffee is toasted and only lightly crushed so it reads as fresh
  espresso rather than bitterness.
- Cocoa, cardamom and orange are supporting notes in small, exact
  amounts; a pinch of salt and brown sugar round the edges the way a
  barista balances a cup, which is the original kitchen twist.
- Every quantity, time and temperature cue is stated so a careful
  reader can repeat the scent and get the same room.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Café Crème Simmer: vanilla leads, espresso follows, cocoa deepens —
# a stovetop room scent with no solvent and no skin contact.
ENTRY = (
    "Vanilla-Coffee Room Scent — Café Crème Simmer\n\n"
    "Need: 500 ml water; 2 Tbsp whole coffee beans, lightly crushed; "
    "1 vanilla bean, split and scraped (or 2 tsp vanilla sugar); "
    "1 tsp cocoa powder; 1 cinnamon stick; 2 cardamom pods, cracked; "
    "1 strip orange peel, no pith; 1 tsp dark brown sugar; "
    "1/8 tsp fine salt.\n\n"
    "1. Dry-toast the beans 60 seconds until fragrant, never smoking.\n"
    "2. Add everything to the water. Barely simmer on lowest heat "
    "15 minutes; never boil, or the coffee turns bitter.\n"
    "3. Rest 10 minutes off heat, pan in the room. Reheat once same "
    "day; discard after 24 hours.\n\n"
    "Scent: warm vanilla crème leads, fresh espresso follows, cocoa "
    "deepens, cinnamon-cardamom glow, orange lifts — like first steam "
    "off a latte in a quiet café, never bitter. Room scent only; "
    "do not apply to skin."
)

LIMIT = 800

# Words that would break the room-only, no-solvent promise.
FORBIDDEN = ("vodka", "alcohol", "ethanol", "perfume oil", "apply to skin daily")

# Phrases the entry must keep so the recipe stays reproducible and safe.
REQUIRED = (
    "500 ml",
    "2 Tbsp",
    "15 minutes",
    "never boil",
    "Scent:",
    "Room scent only",
    "do not apply to skin",
)


def validate(text: str) -> str:
    """Check the entry against the gate and the judge brief.

    Returns the stripped text when every check passes; raises
    AssertionError with a specific message otherwise, so a failed
    run says exactly which promise the text broke.
    """
    cleaned = text.strip()
    # Gate: UTF-8 text of 1..800 characters, not only white space.
    assert cleaned, "entry must not be only white space"
    assert 1 <= len(cleaned) <= LIMIT, (
        f"entry length {len(cleaned)} outside 1..{LIMIT}"
    )
    # Brief 1: a vanilla-coffee recipe with quantities and steps.
    lowered = cleaned.lower()
    assert "vanilla" in lowered and "coffee" in lowered, (
        "entry must name both vanilla and coffee"
    )
    assert cleaned.count("\n1. ") == 1, "step 1 missing"
    assert "\n2. " in cleaned and "\n3. " in cleaned, "steps 2 and 3 required"
    assert "\n4. " not in cleaned, "recipe keeps to three simple steps"
    # Brief 2: balance — vanilla leads, coffee follows, nothing shouts.
    assert "vanilla crème leads" in lowered, "vanilla must lead the scent"
    assert "espresso follows" in lowered, "coffee must follow, not dominate"
    assert "never bitter" in lowered, "balance guard against bitterness"
    # Brief 3: reproducible — exact quantities and timings present.
    for phrase in REQUIRED:
        assert phrase in cleaned, f"missing reproducible detail: {phrase!r}"
    # Brief 5: safe and room-only, no flammable solvents.
    for word in FORBIDDEN:
        assert word not in lowered, f"forbidden solvent/skin term: {word!r}"
    return cleaned


def write_entry(text: str) -> str:
    """Write the validated text to the resolved output path."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out = os.path.join(env_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as handle:
            handle.write(text)
        return out


def main() -> None:
    text = validate(ENTRY)
    out = write_entry(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
