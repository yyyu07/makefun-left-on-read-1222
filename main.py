"""Left on Read, One Sentence: Your Funniest Excuse."""

import os

SENTENCE = (
    "I opened your message, wrote three perfect replies in my head, "
    "and my brain filed them as sent."
)


def main():
    print(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "output.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
