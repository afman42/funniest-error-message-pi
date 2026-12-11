"""Write a deterministic, single-sentence real-life error message."""

import os
import re


TEXT = (
    "ERR_LOAD_UNBALANCED: Your washing machine cannot spin because the fitted "
    "sheet has taken the other clothes hostage."
)


def main():
    assert TEXT.endswith(".") and TEXT.count(".") == 1, "Expected one terminal period"
    assert not any(char in TEXT for char in "!?\r\n"), "Expected one sentence on one line"
    assert 1 <= len(TEXT.split()) <= 25, "Expected at most 25 words"
    assert re.match(r"\AERR_[A-Z][A-Z0-9_]*: ", TEXT), "Expected a realistic error code"

    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as output:
        output.write(TEXT)

    print(f"Word count: {len(TEXT.split())}")
    print(f"Sentence count: {TEXT.count('.')}")
    print(TEXT)


if __name__ == "__main__":
    main()
