"""Keys locked themselves inside: one-sentence excuse, in the keys' voice."""

import os

SENTENCE = (
    "The locksmith called my teeth 'tired,' cut a younger me in "
    "ninety seconds, and you paid him, so I stayed home to meet my "
    "replacement properly."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
