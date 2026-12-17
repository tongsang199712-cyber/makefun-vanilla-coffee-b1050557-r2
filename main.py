"""make.fun entry: writes the entry text to /output/entry.txt.

Output resolution: $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set
(local testing), otherwise /output/entry.txt, falling back to
output/entry.txt when /output is not writable.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = 'Vanilla-Coffee Room Scent — Café Crème Simmer\n\nNeed: 500 ml water; 2 Tbsp whole coffee beans, lightly crushed; 1 vanilla bean, split and scraped (or 2 tsp vanilla sugar); 1 tsp cocoa powder; 1 cinnamon stick; 2 cardamom pods, cracked; 1 strip orange peel, no pith; 1 tsp dark brown sugar; 1/8 tsp fine salt.\n\n1. Dry-toast beans 60 seconds until fragrant, not smoking.\n2. Add everything to the water. Barely simmer on lowest heat 15 minutes; never boil.\n3. Rest 10 minutes off heat, keep pan in the room. Reheat once same day; discard after 24 hours.\n\nScent: vanilla crème leads, fresh espresso follows, cocoa deepens, cinnamon-cardamom warm, orange lifts — a quiet luxury café, never bitter. Room scent only; do not apply to skin.'

LIMIT = 800


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert text.strip(), "entry must not be only white space"
    assert "500 ml" in text and "2 Tbsp" in text
    assert "Scent:" in text
    assert "Room scent only" in text
    assert "do not apply to skin" in text.lower()
    assert "vodka" not in text.lower() and "alcohol" not in text.lower()
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        os.makedirs(env_dir, exist_ok=True)
        out = os.path.join(env_dir, "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    else:
        try:
            os.makedirs("/output", exist_ok=True)
            out = "/output/entry.txt"
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
        except OSError:
            os.makedirs("output", exist_ok=True)
            out = "output/entry.txt"
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
