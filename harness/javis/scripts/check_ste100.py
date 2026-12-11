#!/usr/bin/env python3
"""Deterministic ASD-STE100 checker for prose in Markdown files or stdin."""

import argparse
import re
import sys
from pathlib import Path

UNAPPROVED_WORDS = {
    "utilize": "use",
    "utilizes": "uses",
    "utilized": "used",
    "utilizing": "using",
    "leverage": "use",
    "leverages": "uses",
    "leveraged": "used",
    "leveraging": "using",
    "ensure": "make sure",
    "ensures": "makes sure",
    "ensured": "made sure",
    "ensuring": "making sure",
    "modify": "change",
    "modifies": "changes",
    "modified": "changed",
    "modifying": "changing",
    "require": "need",
    "requires": "needs",
    "required": "needed",
    "requiring": "needing",
    "retain": "keep",
    "retains": "keeps",
    "retained": "kept",
    "retaining": "keeping",
    "commence": "start",
    "commences": "starts",
    "commenced": "started",
    "commencing": "starting",
    "terminate": "stop",
    "terminates": "stops",
    "terminated": "stopped",
    "terminating": "stopping",
    "provide": "give",
    "provides": "gives",
    "provided": "gave",
    "providing": "giving",
    "allow": "let",
    "allows": "lets",
    "allowed": "let",
    "allowing": "letting",
    "enable": "make it possible to",
    "enables": "makes it possible to",
    "enabled": "made it possible to",
    "enabling": "making it possible to",
    "perform": "do",
    "performs": "does",
    "performed": "did",
    "performing": "doing",
    "execute": "run",
    "executes": "runs",
    "executed": "ran",
    "executing": "running",
    "implement": "add or build",
    "implements": "adds or builds",
    "implemented": "added or built",
    "implementing": "adding or building",
    "obtain": "get",
    "obtains": "gets",
    "obtained": "got",
    "obtaining": "getting",
    "attempt": "try",
    "attempts": "tries",
    "attempted": "tried",
    "attempting": "trying",
    "currently": "now",
    "however": "but",
    "therefore": "so",
    "simply": "(delete)",
    "just": "(delete)",
    "various": "many or several",
    "multiple": "many or several",
    "via": "with or through",
    "within": "in",
    "regarding": "about",
    "subsequent": "next",
    "existing": "current",
    "following": "next or these",
}

NOMINALIZATIONS = {
    "deployment": "deploy",
    "uniqueness": "unique",
    "implementation": "build or change",
    "modification": "change",
    "execution": "run",
    "verification": "check or test",
    "validation": "check",
    "configuration": "config",
    "refactoring": "change",
}

NO_ACTOR_VERBS = (
    "added",
    "backfilled",
    "changed",
    "created",
    "deleted",
    "dropped",
    "fixed",
    "implemented",
    "migrated",
    "modified",
    "moved",
    "refactored",
    "removed",
    "replaced",
    "synced",
    "trimmed",
    "updated",
    "verified",
)

ING_ALLOWLIST = {
    "during",
    "string",
    "thing",
    "nothing",
    "something",
    "everything",
    "warning",
    "setting",
    "heading",
    "meaning",
    "spring",
    "ring",
    "bring",
    "king",
    "wing",
}

UNAPPROVED_PHRASE_RE = re.compile(r"\bprior\s+to\b", re.IGNORECASE)
UNAPPROVED_WORD_RE = re.compile(
    r"\b(" + "|".join(re.escape(w) for w in UNAPPROVED_WORDS) + r")\b",
    re.IGNORECASE,
)
NOMINALIZATION_RE = re.compile(
    r"\b(" + "|".join(re.escape(w) for w in NOMINALIZATIONS) + r")\b",
    re.IGNORECASE,
)
NO_ACTOR_RE = re.compile(
    r"^(" + "|".join(re.escape(w) for w in NO_ACTOR_VERBS) + r")\b",
    re.IGNORECASE,
)
ING_WORD_RE = re.compile(r"\b([A-Za-z]{4,}ing)\b", re.IGNORECASE)
FILLER_RE = re.compile(r"\b(note that|please note|in order to)\b", re.IGNORECASE)
INLINE_LIST_RE = re.compile(r",\s+[^,]+,\s+(?:and|or)\b", re.IGNORECASE)

CONTRACTION_RE = re.compile(
    r"\b(?:[A-Za-z]+n't|(?:it|that|there|what|here|who)'s|[A-Za-z]+'(?:re|ve|ll|d))\b",
    re.IGNORECASE,
)
LATIN_ABBR_RE = re.compile(r"(?:^|[\s(])(e\.g\.|i\.e\.|etc\.)", re.IGNORECASE)
LONG_DASH_RE = re.compile(r"—| -- ")
URL_RE = re.compile(r"https?://\S+")
PATH_RE = re.compile(
    r"(?:^|(?<=\s))(?:\.\.?/|/)[\w./-]+|[\w-]+/[\w-]+/[\w./-]+|[\w./-]+/[\w-]+\.[a-z0-9]+",
    re.IGNORECASE,
)
SLASH_JOIN_RE = re.compile(r"\b[A-Za-z]+/[A-Za-z]+\b")

SOFT_MODAL_RE = re.compile(r"\b(should|would|could|might|may)\b", re.IGNORECASE)
BE_PARTICIPLE_RE = re.compile(
    r"\b(am|is|are|was|were|be|been)\s+([a-z]+(?:ed|en|ing))\b",
    re.IGNORECASE,
)
HAVE_PARTICIPLE_RE = re.compile(
    r"\b(have|has)\s+([a-z]+(?:ed|en))\b",
    re.IGNORECASE,
)

LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")
INLINE_CODE_RE = re.compile(r"`[^`]+`")
LIST_PREFIX_RE = re.compile(r"^\s*(?:[-*+•]|\d+[.)])\s+")
BLOCKQUOTE_PREFIX_RE = re.compile(r"^\s*>\s*")


def extract_prose_lines(text: str) -> list[tuple[int, str]]:
    """Return (line_number, cleaned_prose_line) tuples outside frontmatter and code blocks."""
    lines = text.splitlines()
    result: list[tuple[int, str]] = []
    idx = 0

    if lines and lines[0].strip() == "---":
        idx = 1
        while idx < len(lines) and lines[idx].strip() != "---":
            idx += 1
        idx += 1

    in_fence = False
    while idx < len(lines):
        line_no = idx + 1
        raw = lines[idx]
        idx += 1
        stripped = raw.strip()

        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not stripped:
            continue
        if stripped.startswith("#") or stripped.startswith("|"):
            continue

        cleaned = BLOCKQUOTE_PREFIX_RE.sub("", raw)
        cleaned = LIST_PREFIX_RE.sub("", cleaned)
        cleaned = LINK_RE.sub(r"\1", cleaned)
        cleaned = INLINE_CODE_RE.sub("CODE", cleaned)
        cleaned = cleaned.replace("**", "").replace("__", "").strip()
        if cleaned:
            result.append((line_no, cleaned))

    return result


def split_sentences(prose_lines: list[tuple[int, str]]) -> list[tuple[int, str]]:
    """Split prose lines into (start_line, sentence) pairs."""
    sentences: list[tuple[int, str]] = []
    for line_no, line in prose_lines:
        protected = re.sub(
            r"\b(e\.g\.|i\.e\.|etc\.)",
            lambda m: m.group(0).replace(".", "<DOT>"),
            line,
            flags=re.IGNORECASE,
        )
        parts = re.split(r"(?<=[.!?])\s+", protected)
        for part in parts:
            sentence = part.replace("<DOT>", ".").strip()
            if sentence:
                sentences.append((line_no, sentence))
    return sentences


def check_text(source: str, text: str, max_words: int) -> list[str]:
    """Check text and return formatted violation strings."""
    violations: list[str] = []
    prose_lines = extract_prose_lines(text)
    sentences = split_sentences(prose_lines)

    for line_no, sentence in sentences:
        words = re.findall(r"[A-Za-z0-9'-]+", sentence)
        if len(words) > max_words:
            violations.append(
                f"{source}:{line_no}: [word-count] {len(words)} words exceeds limit of {max_words}"
            )

        no_actor_match = NO_ACTOR_RE.match(sentence)
        if no_actor_match:
            verb = no_actor_match.group(1)
            violations.append(
                f"{source}:{line_no}: [no-actor] '{verb}...' has no subject -> add an actor such as 'I'"
            )

        if UNAPPROVED_PHRASE_RE.search(sentence):
            violations.append(
                f"{source}:{line_no}: [unapproved-word] 'prior to' -> use 'before'"
            )

        for match in UNAPPROVED_WORD_RE.finditer(sentence):
            word = match.group(1)
            replacement = UNAPPROVED_WORDS[word.lower()]
            violations.append(
                f"{source}:{line_no}: [unapproved-word] '{word}' -> use '{replacement}'"
            )

        for match in NOMINALIZATION_RE.finditer(sentence):
            word = match.group(1)
            replacement = NOMINALIZATIONS[word.lower()]
            violations.append(
                f"{source}:{line_no}: [nominalization] '{word}' -> use '{replacement}'"
            )

        for match in ING_WORD_RE.finditer(sentence):
            word = match.group(1)
            if word.lower() not in ING_ALLOWLIST:
                violations.append(
                    f"{source}:{line_no}: [ing-word] '{word}' -> use a simple verb or noun"
                )

        for match in FILLER_RE.finditer(sentence):
            violations.append(
                f"{source}:{line_no}: [filler] '{match.group(1)}' -> delete filler phrase"
            )

        if INLINE_LIST_RE.search(sentence):
            violations.append(
                f"{source}:{line_no}: [inline-list] 3 or more comma items -> use a vertical list"
            )

        for match in CONTRACTION_RE.finditer(sentence):
            violations.append(
                f"{source}:{line_no}: [contraction] '{match.group(0)}'"
            )

        for match in LATIN_ABBR_RE.finditer(sentence):
            violations.append(
                f"{source}:{line_no}: [latin-abbr] '{match.group(1)}'"
            )

        if LONG_DASH_RE.search(sentence):
            violations.append(
                f"{source}:{line_no}: [punctuation] long dash is banned"
            )

        slash_check = URL_RE.sub("", sentence)
        slash_check = PATH_RE.sub("", slash_check)
        for match in SLASH_JOIN_RE.finditer(slash_check):
            violations.append(
                f"{source}:{line_no}: [slash-join] '{match.group(0)}' -> use 'and' or 'or'"
            )

        for match in SOFT_MODAL_RE.finditer(sentence):
            violations.append(
                f"{source}:{line_no}: [soft-modal] '{match.group(1)}' -> use 'must', 'can', or 'will'"
            )

        for match in BE_PARTICIPLE_RE.finditer(sentence):
            violations.append(
                f"{source}:{line_no}: [grammar-ban] '{match.group(0)}' (passive or continuous)"
            )

        for match in HAVE_PARTICIPLE_RE.finditer(sentence):
            violations.append(
                f"{source}:{line_no}: [grammar-ban] '{match.group(0)}' (present perfect)"
            )

    return violations


def main() -> int:
    parser = argparse.ArgumentParser(description="Check prose for strict ASD-STE100 compliance.")
    parser.add_argument("paths", nargs="*", help="Markdown or text files to check (or '-' for stdin).")
    parser.add_argument("--stdin", action="store_true", help="Read text from standard input.")
    parser.add_argument("--max-words", type=int, default=25, help="Max words per sentence (default: 25).")
    parser.add_argument("--procedural", action="store_true", help="Set max words per sentence to 20.")
    args = parser.parse_args()

    max_words = 20 if args.procedural else args.max_words
    all_violations: list[str] = []

    if args.stdin or args.paths == ["-"]:
        content = sys.stdin.read()
        all_violations.extend(check_text("<stdin>", content, max_words))
    elif args.paths:
        for raw_path in args.paths:
            path = Path(raw_path)
            if not path.is_file():
                print(f"{raw_path}:0: [io] file not found", file=sys.stderr)
                return 1
            content = path.read_text(encoding="utf-8")
            all_violations.extend(check_text(raw_path, content, max_words))
    else:
        parser.print_help(sys.stderr)
        return 1

    if all_violations:
        for item in all_violations:
            print(item)
        return 1

    target = "stdin" if (args.stdin or args.paths == ["-"]) else f"{len(args.paths)} file(s)"
    print(f"ASD-STE100 PASS: {target} checked (max {max_words} words/sentence).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
