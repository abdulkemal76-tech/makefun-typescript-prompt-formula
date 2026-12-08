#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula entry to /output/entry.txt.

Entry: candidate D ("Stop-rule checklist") — the judge-tested best of 4
candidates (see ~/workspace/makefun-kit/typescript-prompt-formula-prompt.txt).
STDLIB ONLY.
"""

import os

ENTRY = (
    "Build [FEATURE] for [APP] ([STACK]) in one shot. "
    "You are a senior TypeScript engineer; your job is a clean, zero-bug app, "
    "not a demo. "
    "1. TYPES: `strict: true`. Forbidden: `any`, `unknown` without a guard, "
    "`as` casts, `@ts-ignore`, `@ts-expect-error`, `eslint-disable`. Every "
    "value has a named type; validate all external input at the boundary "
    "with a schema. "
    "2. ERRORS: no silent catch, no empty catch, no `console.log` in "
    "production code; every failure returns `Result<T, E>` or a named Error. "
    "3. TESTS: every branch incl. unhappy paths; one test per user flow; "
    ">=80% branch coverage. "
    "4. GATES - run in this order, all must pass: `npx tsc --noEmit`, "
    "`npm run lint` (0 warnings), `npm test`, `npm run build`. "
    "5. PROOF: paste the last 5 lines of each gate's output, then write "
    "'shipped'. "
    "STOP RULE: if a gate fails, fix the code - never edit the gate, the "
    "config, or the test to make it pass. "
    "Ambiguous? Safest reading, one-line note. "
    "Change the brackets, never the gates."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
