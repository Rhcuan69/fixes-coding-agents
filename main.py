"""One Sentence That Fixes Coding Agents — make.fun entry.

Writes a single system-prompt line to /output/entry.txt: a concrete,
pasteable instruction that closes the verification loop coding agents
most often skip — declaring a task done without proving the fix.
"""

import os

ENTRY = "Do not declare the task done until the new test fails without your change and passes with it."

# Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1-200
# characters, not only whitespace. Fail loudly rather than emit a
# line the sealed scorer would reject.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
assert ENTRY.strip(), "entry must not be only whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
