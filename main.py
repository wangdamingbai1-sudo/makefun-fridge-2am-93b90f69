# The Fridge at 2 AM: one line, printed and written to entry.txt.
import os

LINE = (
    'I hid the snacks so '
    'tomorrow-you could finally win one argument.'
)

if __name__ == "__main__":
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
