"""Too Short for the Night Shift — writes the entry picture to /output/entry.png."""
import os
import shutil

def main() -> None:
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")

if __name__ == "__main__":
    main()

# Revision: competition badges added to README for kit check.
