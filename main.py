"""One-line excuse from a guilty, grudge-bearing toaster."""

import os

LINE = (
    "You've left my crumb tray unemptied since March, so I kept your "
    "sourdough on setting 6 until it joined the fossils down there."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Fall back to a local output folder if /output is not writable.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
