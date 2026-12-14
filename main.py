import os

# Revised: drops checked against the public notes, beginner steps kept.
text = (
    "Bright Bloom (inspired-by, not a copy): into 30 ml perfumer's alcohol add "
    "8 drops bergamot + 6 drops sweet orange (top); 6 drops rose absolute + 4 drops jasmine + 2 drops lychee fragrance oil (heart); "
    "5 drops patchouli + 3 drops vetiver + 4 drops vanilla + 3 drops white musk oil (base). "
    "Shake, rest 7 days in a dark cupboard, shake daily, then top up with 5 ml distilled water, "
    "rest 2 more days, strain through a coffee filter into a spray bottle. Patch-test first; "
    "for softer sillage halve the patchouli; for extra sparkle add 2 drops bergamot."
)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
