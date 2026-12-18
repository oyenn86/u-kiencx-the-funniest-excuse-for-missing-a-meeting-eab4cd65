"""Write one funny excuse for missing a meeting to /output/entry.txt."""

import os

EXCUSE = (
    "I rehearsed in the shower, got a standing ovation from the shampoo, "
    "and my brain marked the meeting attended."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
    except OSError:
        # Local runs may not be able to create /output; keep the same
        # one-line artifact beside the program instead.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
