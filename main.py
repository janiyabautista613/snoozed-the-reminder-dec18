import os

# The excuse: a relatable act (snoozing the calendar reminder) blamed on
# misplaced confidence, with the twist saved for the last three words.
# Present tense ("has never met me") keeps the self-own live, not past.
# One English sentence, 19 words, well under the 150-character gate.
EXCUSE = (
    "Sorry, my calendar reminded me, so I snoozed it with the "
    "confidence of someone who has never met me."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
