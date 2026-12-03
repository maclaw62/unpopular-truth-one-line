"""One Sentence, One Unpopular Truth: print the single entry sentence."""

import os

LINE = (
    "Most people don't want the truth; they want a version of it "
    "that lets them keep doing exactly what they were already doing."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
