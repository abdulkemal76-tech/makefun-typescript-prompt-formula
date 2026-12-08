# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/abdulkemal76-tech/makefun-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/abdulkemal76-tech/makefun-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Entry for the [make.fun bounty "One-Shot TypeScript Prompt Formula"](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351): a reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass.

## Run

```sh
python3 main.py   # writes the formula to /output/entry.txt
```

## The formula

> Build [FEATURE] for [APP] ([STACK]) in one shot. You are a senior TypeScript engineer; your job is a clean, zero-bug app, not a demo. 1. TYPES: `strict: true`. Forbidden: `any`, `unknown` without a guard, `as` casts, `@ts-ignore`, `@ts-expect-error`, `eslint-disable`. Every value has a named type; validate all external input at the boundary with a schema. 2. ERRORS: no silent catch, no empty catch, no `console.log` in production code; every failure returns `Result<T, E>` or a named Error. 3. TESTS: every branch incl. unhappy paths; one test per user flow; ≥80% branch coverage. 4. GATES — run in this order, all must pass: `npx tsc --noEmit`, `npm run lint` (0 warnings), `npm test`, `npm run build`. 5. PROOF: paste the last 5 lines of each gate's output, then write 'shipped'. STOP RULE: if a gate fails, fix the code — never edit the gate, the config, or the test to make it pass. Ambiguous? Safest reading, one-line note. Change the brackets, never the gates.

## Why this shape

- **Role + concrete constraints first:** strict typing with every escape hatch named and banned, explicit error handling, tests with a coverage number, and a build/lint gate named as non-negotiable.
- **A verification loop with proof:** the four gates run in order, and the agent must paste the last 5 lines of each gate's output before it may say "shipped".
- **Reusable across projects:** fill the `[FEATURE]` / `[APP]` / `[STACK]` brackets — the gates never change.
- **970 characters** — inside the competition's 1–1000 character gate, and every line earns its place.

## License

MIT — see [LICENSE](LICENSE).
