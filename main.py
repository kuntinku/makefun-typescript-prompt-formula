#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

Writes the reusable prompt formula a developer pastes to an AI
coding agent to ship a clean, zero-bug TypeScript app in one shot:
role, concrete engineering constraints (strict typing with no
escape hatches, explicit error handling, tests, a clean build and
lint gate), a verification loop with the proof required before
calling the app shipped, and placeholders so it works for any
project.
"""

import os

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP] in TypeScript "
    "with strict mode on: no `any`, no `as` casts, no `@ts-ignore`, "
    "no `@ts-expect-error`. Every function declares its parameter "
    "and return types. Every failure is a typed error the caller "
    "must handle \u2014 never an empty catch, never a silent fallback, "
    "never `console.log` as error handling. Write tests for the happy "
    "path, every error path, and the edge cases. Then verify: run "
    "`npm run build`, `npm run lint`, and `npm test`; all three must "
    "pass with zero warnings. Fix each failure at its cause \u2014 never "
    "by loosening a type, deleting a test, or skipping a check. "
    "Before you call it shipped, show the passing build, lint, and "
    "test output, the files changed, and one line per feature saying "
    "what you tested and what it proved. If any gate fails, it is "
    "not shipped: say what failed and fix it. Swap [APP] for any "
    "project; add [STACK] to pin the framework."
)

# The competition gates entry.txt at 1-1000 characters (UTF-8 text,
# not only white space). Enforced here so an over-long formula fails
# loudly at build time, not silently on the server.
MAX_CHARS = 1000


def main() -> None:
    # The gate counts the whole file: line plus its trailing newline.
    text = ENTRY.strip() + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
