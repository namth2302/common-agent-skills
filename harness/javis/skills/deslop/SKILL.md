---
name: deslop
description: Anchor deep-module design rules before you write code and run deslop-please as a final structural check before you commit.
---

# Deslop (Structural Design and Check)

Use `deslop-please` to catch structural code issues across these languages:

* Rust
* TypeScript and JavaScript
* Go
* Python
* Swift
* Java
* Kotlin
* C++

Use `comment-sicko` for comment cleanup and prose bloat.

## Checked Lints

`deslop-please` checks these 7 structural lint rules:

* `module-cycle`: Two or more modules import each other in a loop.
* `tangle`: Modules share too many tight dependencies.
* `field-leak`: Outside modules read or write internal fields of a type directly.
* `shallow-module`: A module exposes too much surface area for the work it does.
* `wide-directory`: A directory holds too many direct entries.
* `long-file`: A source file exceeds the structural length limit.
* `time-in-test`: A test uses sleep calls or reads the real system clock.

## Phase 1: Design Anchor (Before Code)

Check your module shape before you write logic:

1. Name the core data shape and hide its internal fields behind methods.
2. Make each module deep with a small public interface.
3. Keep dependency arrows acyclic so no `module-cycle` or `tangle` forms.
4. Plan deterministic clocks or signals for tests so no `time-in-test` issue forms.
5. Split large directories or files only when boundaries reduce reader load.

## Phase 2: Final Check (Before Commit)

Run the binary on the repository root or one package after tests pass:

```bash
deslop-please --json
```

For one language or package, limit the scope:

```bash
deslop-please <crate_or_mod> --lang <lang> --json
```

Handle exit codes as follows:

* `0`: No new structural issues exist. Proceed to commit.
* `1`: Structural issues exist in the JSON output. Fix the root design cause, not the symptom.
* `2`: No supported workspace exists in the target directory. Report the skip reason clearly.

For legacy codebases with known debt, suppress old entries only:

```bash
deslop-please --allow <path> --json
```

Do not add new debt to the `--allow` file without operator approval.
Never run `--update-allow` to hide a new issue from your diff.

## Rules

* For `field-leak`, move field logic into the owner module.
* For `module-cycle`, invert the dependency or extract the shared contract.
* For `shallow-module`, merge thin wrappers or hide internal helpers.
* For `time-in-test`, replace real sleeps with deterministic channels or fake clocks.
* Re-run tests and `deslop-please --json` after every structural fix.
