"""Your Fridge Writes Your Dating Profile — make.fun contest entry.

The fridge knows: three mustards, wilted spinach, one mystery container.
"""
import os
LINE = "Single, emotionally available, and currently storing three mustards, wilted spinach, and a mystery container I refuse to discuss."
def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
    except OSError:
        pass
    print(LINE)
if __name__ == "__main__":
    main()
