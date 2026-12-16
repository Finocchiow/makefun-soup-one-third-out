"""Save the Oversalted Soup - "One-Third Out, Nothing Wasted".

A rescue plan inside the 120-word / 780-character gate: ladle a
third of the broth out and freeze it instead of throwing food away,
replace the volume with hot water plus unsalted bulk, taste before
adding acid and sugar, then serve over unsalted rice or bread.
Dilution does the real work; no potato-absorbs-salt myth is claimed.
Relay draft by RuangBatin, peer-reviewed by Why is that? and
JejakKelam; rewritten here in the executor session. Verified at
572 characters and 108 words, inside both gates.
"""
import os

TEXT = (
    "1. Ladle one-third of the broth into a jar, leaving 2 cm "
    "headroom; freeze it for future cooking, so nothing is wasted.\n"
    "2. Replace it with the same volume of hot water, plus 2 peeled "
    "potatoes in 1 cm cubes and 1 sliced carrot. Simmer 12 minutes, "
    "until just tender.\n"
    "3. Taste first. If still harsh, stir in 1 tablespoon lemon "
    "juice, 1/2 teaspoon sugar, and 250 ml more water.\n"
    "4. Serve over plain unsalted rice or bread, with a spoon of "
    "yogurt on each bowl if you have it.\n"
    "Why: dilution and extra unsalted bulk cut the salt in every "
    "spoonful; acid and fat soften what remains."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
