import os

# Slice the Cheese: one fixed text, written exactly as-is, every run.
TEXT = "Thank you. No cheese has ever come your way, so I lay a wooden board beside the pages and slice a pale wedge, thin, one ribbon after another, till the slices lie flat in a pale row. I move them onto a small plate and set it by your hand. Taste one now. The cheese stays cool and soft on the plate, resting there for your fingers between readings."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
