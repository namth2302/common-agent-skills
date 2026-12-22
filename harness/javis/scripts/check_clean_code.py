#!/usr/bin/env python3
"""Deterministic Uncle Bob Clean Code linter for Python and brace languages."""

import argparse
import ast
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

DEFAULT_MAX_FUNC_LINES = 30
DEFAULT_MAX_ARGS = 3
DEFAULT_MAX_NESTING = 3
DEFAULT_MAX_CLASS_METHODS = 10
DEFAULT_MAX_CLASS_LINES = 200

EXIT_PASS = 0
EXIT_VIOLATIONS = 1
EXIT_ERROR = 2

ALLOWED_MAGIC_NUMBERS = frozenset({-1, 0, 1, 2})
ALLOWED_SINGLE_LETTER_PARAMS = frozenset({"x", "y", "z", "_"})
SELF_PARAMS = frozenset({"self", "cls"})
FLAG_PREFIXES = ("is_", "has_", "use_", "enable_", "allow_", "should_")
PLACEHOLDER_NAMES = frozenset({
    "foo",
    "bar",
    "baz",
    "qux",
    "temp",
    "tmp",
    "stuff",
    "thing",
    "data",
    "process_data",
    "handle_data",
    "do_stuff",
})

SKIP_DIRS = frozenset({
    ".git",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "dist",
    "build",
    "target",
    ".mypy_cache",
    ".pytest_cache",
})

PYTHON_EXTS = frozenset({".py"})
BRACE_EXTS = frozenset({".ts", ".tsx", ".js", ".jsx", ".go", ".java", ".kt", ".rs", ".cpp", ".cc", ".c"})
SUPPORTED_EXTS = PYTHON_EXTS | BRACE_EXTS

CONTROL_FLOW_NODES = (
    ast.If,
    ast.For,
    ast.AsyncFor,
    ast.While,
    ast.Try,
    ast.With,
    ast.AsyncWith,
)

BRACE_FUNC_RE = re.compile(
    r"^\s*(?:export\s+)?(?:async\s+)?(?:function\s+([A-Za-z_]\w*)|func\s+(?:\([^)]*\)\s*)?([A-Za-z_]\w*))"
    r"\s*\(([^)]*)\)[^{]*\{"
)
BRACE_PARAMS_GROUP = 3
BRACE_FLAG_RE = re.compile(
    r"(?:\b(?:boolean|bool)\b|=\s*(?:true|false)\b|\b(?:is|has|use|enable|allow|should)(?:_|[A-Z]))"
)
EMPTY_CATCH_RE = re.compile(r"\bcatch\s*(?:\([^)]*\))?\s*\{\s*\}")

ANSI_RED = "\x1b[31m"
ANSI_YELLOW = "\x1b[33m"
ANSI_CYAN = "\x1b[36m"
ANSI_BOLD = "\x1b[1m"
ANSI_RESET = "\x1b[0m"


@dataclass(frozen=True)
class CleanCodeRule:
    """Metadata and Uncle Bob reference for one Clean Code rule."""

    rule_id: str
    chapter: str
    principle: str
    fix_hint: str


@dataclass(frozen=True)
class Thresholds:
    """Configurable numeric limits for Clean Code checks."""

    max_func_lines: int = DEFAULT_MAX_FUNC_LINES
    max_args: int = DEFAULT_MAX_ARGS
    max_nesting: int = DEFAULT_MAX_NESTING
    max_class_methods: int = DEFAULT_MAX_CLASS_METHODS
    max_class_lines: int = DEFAULT_MAX_CLASS_LINES


@dataclass(frozen=True)
class CheckContext:
    """Shared context passed to file-level and node-level analyzers."""

    path: str
    lines: tuple[str, ...]
    thresholds: Thresholds


@dataclass(frozen=True)
class Violation:
    """One Clean Code rule violation with source line highlight context."""

    path: str
    line: int
    symbol: str
    rule_id: str
    message: str
    snippet_line: str


RULES: dict[str, CleanCodeRule] = {
    "function-too-long": CleanCodeRule(
        rule_id="function-too-long",
        chapter="Clean Code Ch. 3",
        principle="Functions: Small",
        fix_hint="Extract cohesive helper functions so each function does one thing.",
    ),
    "too-many-args": CleanCodeRule(
        rule_id="too-many-args",
        chapter="Clean Code Ch. 3",
        principle="Function Arguments",
        fix_hint="Group related arguments into a typed object or dataclass.",
    ),
    "flag-argument": CleanCodeRule(
        rule_id="flag-argument",
        chapter="Clean Code Ch. 3",
        principle="Flag Arguments",
        fix_hint="Split into two explicit functions or pass a clear mode enum.",
    ),
    "deep-nesting": CleanCodeRule(
        rule_id="deep-nesting",
        chapter="Clean Code Ch. 3",
        principle="Blocks and Indenting",
        fix_hint="Use early returns, guard clauses, or extract inner blocks.",
    ),
    "non-descriptive-name": CleanCodeRule(
        rule_id="non-descriptive-name",
        chapter="Clean Code Ch. 2",
        principle="Meaningful Names",
        fix_hint="Rename to reveal intent and domain role without placeholders.",
    ),
    "magic-number": CleanCodeRule(
        rule_id="magic-number",
        chapter="Clean Code Ch. 17",
        principle="G25: Replace Magic Numbers with Named Constants",
        fix_hint="Bind the literal to an UPPER_CASE named constant.",
    ),
    "swallowed-exception": CleanCodeRule(
        rule_id="swallowed-exception",
        chapter="Clean Code Ch. 7",
        principle="Error Handling",
        fix_hint="Catch specific errors and handle, log, or re-raise them.",
    ),
    "god-class": CleanCodeRule(
        rule_id="god-class",
        chapter="Clean Code Ch. 10",
        principle="Classes Should Be Small",
        fix_hint="Split responsibilities into smaller cohesive classes.",
    ),
}


def _line_at(context: CheckContext, line_no: int) -> str:
    if line_no < 1 or line_no > len(context.lines):
        return ""
    return context.lines[line_no - 1]


def _make_violation(context: CheckContext, finding: tuple[int, str, str, str]) -> Violation:
    line_no, symbol, rule_id, message = finding
    return Violation(
        path=context.path,
        line=line_no,
        symbol=symbol,
        rule_id=rule_id,
        message=message,
        snippet_line=_line_at(context, line_no),
    )


def _count_effective_lines(lines: tuple[str, ...], line_range: tuple[int, int], comment_prefix: str) -> int:
    start_line, end_line = line_range
    count = 0
    for idx in range(max(1, start_line) - 1, min(len(lines), end_line)):
        stripped = lines[idx].strip()
        if stripped and not stripped.startswith(comment_prefix):
            count += 1
    return count


def _collect_py_params(node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[ast.arg]:
    all_args = list(node.args.posonlyargs) + list(node.args.args) + list(node.args.kwonlyargs)
    if all_args and all_args[0].arg in SELF_PARAMS:
        return all_args[1:]
    return all_args


def _is_bool_annotation(annotation: ast.expr | None) -> bool:
    return isinstance(annotation, ast.Name) and annotation.id == "bool"


def _is_bool_default(default: ast.expr | None) -> bool:
    return isinstance(default, ast.Constant) and isinstance(default.value, bool)


def _param_defaults_map(node: ast.FunctionDef | ast.AsyncFunctionDef) -> dict[str, ast.expr]:
    defaults_map: dict[str, ast.expr] = {}
    pos_args = list(node.args.posonlyargs) + list(node.args.args)
    pos_defaults = list(node.args.defaults)
    offset = len(pos_args) - len(pos_defaults)
    for idx, default_expr in enumerate(pos_defaults):
        defaults_map[pos_args[offset + idx].arg] = default_expr
    for kw_arg, kw_default in zip(node.args.kwonlyargs, node.args.kw_defaults):
        if kw_default is not None:
            defaults_map[kw_arg.arg] = kw_default
    return defaults_map


def _check_py_params(context: CheckContext, node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[Violation]:
    violations: list[Violation] = []
    params = _collect_py_params(node)
    if len(params) > context.thresholds.max_args:
        msg = f"{len(params)} arguments exceeds limit of {context.thresholds.max_args}."
        violations.append(_make_violation(context, (node.lineno, node.name, "too-many-args", msg)))

    defaults_map = _param_defaults_map(node)
    for param in params:
        default_expr = defaults_map.get(param.arg)
        if _is_bool_default(default_expr) or _is_bool_annotation(param.annotation) or param.arg.startswith(FLAG_PREFIXES):
            msg = f"Parameter '{param.arg}' acts as a boolean flag."
            violations.append(_make_violation(context, (node.lineno, node.name, "flag-argument", msg)))
        if (len(param.arg) == 1 and param.arg not in ALLOWED_SINGLE_LETTER_PARAMS) or param.arg.lower() in PLACEHOLDER_NAMES:
            msg = f"Parameter '{param.arg}' is non-descriptive."
            violations.append(_make_violation(context, (node.lineno, node.name, "non-descriptive-name", msg)))
    return violations


def _is_elif_chain(parent: ast.AST, child: ast.AST) -> bool:
    return isinstance(parent, ast.If) and isinstance(child, ast.If) and child in parent.orelse


def _max_py_nesting(node: ast.AST, depth: int) -> tuple[int, int]:
    best = (depth, getattr(node, "lineno", 1))
    for child in ast.iter_child_nodes(node):
        if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        next_depth = depth
        if isinstance(child, CONTROL_FLOW_NODES) and not _is_elif_chain(node, child):
            next_depth = depth + 1
        candidate = _max_py_nesting(child, next_depth)
        if candidate[0] > best[0]:
            best = candidate
    return best


def _iter_shallow_nodes(node: ast.AST) -> list[ast.AST]:
    collected: list[ast.AST] = []
    stack = list(ast.iter_child_nodes(node))
    while stack:
        current = stack.pop()
        if isinstance(current, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        collected.append(current)
        stack.extend(ast.iter_child_nodes(current))
    return collected


def _check_py_magic_numbers(context: CheckContext, node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[Violation]:
    violations: list[Violation] = []
    reported_lines: set[int] = set()
    skip_constants: set[int] = set()
    nodes = _iter_shallow_nodes(node)

    for item in nodes:
        if isinstance(item, ast.UnaryOp) and isinstance(item.op, ast.USub) and isinstance(item.operand, ast.Constant):
            val = item.operand.value
            if not isinstance(val, bool) and isinstance(val, (int, float)) and (-val) in ALLOWED_MAGIC_NUMBERS:
                skip_constants.add(id(item.operand))

    for item in nodes:
        if not isinstance(item, ast.Constant) or id(item) in skip_constants:
            continue
        if isinstance(item.value, bool) or not isinstance(item.value, (int, float)):
            continue
        if item.value not in ALLOWED_MAGIC_NUMBERS and item.lineno not in reported_lines:
            reported_lines.add(item.lineno)
            msg = f"Magic number {item.value!r} appears inside function logic."
            violations.append(_make_violation(context, (item.lineno, node.name, "magic-number", msg)))
    return violations


def _is_pass_only(body: list[ast.stmt]) -> bool:
    return len(body) == 1 and isinstance(body[0], ast.Pass)


def _check_py_exceptions(context: CheckContext, node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[Violation]:
    violations: list[Violation] = []
    for item in _iter_shallow_nodes(node):
        if not isinstance(item, ast.ExceptHandler):
            continue
        if item.type is None:
            violations.append(_make_violation(context, (item.lineno, node.name, "swallowed-exception", "Bare 'except:' catches all exceptions.")))
        elif _is_pass_only(item.body):
            violations.append(_make_violation(context, (item.lineno, node.name, "swallowed-exception", "Exception block silently ignores error with 'pass'.")))
    return violations


def _check_py_function(context: CheckContext, node: ast.FunctionDef | ast.AsyncFunctionDef) -> list[Violation]:
    violations: list[Violation] = []
    end_line = node.end_lineno or node.lineno
    func_lines = _count_effective_lines(context.lines, (node.lineno + 1, end_line), "#")
    if func_lines > context.thresholds.max_func_lines:
        msg = f"Function has {func_lines} effective lines (limit {context.thresholds.max_func_lines})."
        violations.append(_make_violation(context, (node.lineno, node.name, "function-too-long", msg)))

    if (len(node.name) == 1 and node.name != "_") or node.name.lower() in PLACEHOLDER_NAMES:
        violations.append(_make_violation(context, (node.lineno, node.name, "non-descriptive-name", f"Function name '{node.name}' is non-descriptive.")))

    violations.extend(_check_py_params(context, node))
    max_depth, deep_line = _max_py_nesting(node, 0)
    if max_depth > context.thresholds.max_nesting:
        msg = f"Nesting depth {max_depth} exceeds limit of {context.thresholds.max_nesting}."
        violations.append(_make_violation(context, (deep_line, node.name, "deep-nesting", msg)))

    violations.extend(_check_py_magic_numbers(context, node))
    violations.extend(_check_py_exceptions(context, node))
    return violations


def _check_py_class(context: CheckContext, node: ast.ClassDef) -> list[Violation]:
    violations: list[Violation] = []
    methods = [stmt for stmt in node.body if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef))]
    if len(methods) > context.thresholds.max_class_methods:
        msg = f"Class has {len(methods)} methods (limit {context.thresholds.max_class_methods})."
        violations.append(_make_violation(context, (node.lineno, node.name, "god-class", msg)))

    end_line = node.end_lineno or node.lineno
    class_lines = _count_effective_lines(context.lines, (node.lineno, end_line), "#")
    if class_lines > context.thresholds.max_class_lines:
        msg = f"Class has {class_lines} effective lines (limit {context.thresholds.max_class_lines})."
        violations.append(_make_violation(context, (node.lineno, node.name, "god-class", msg)))
    return violations


def analyze_python(context: CheckContext, source: str) -> list[Violation]:
    """Analyze one Python source string for Uncle Bob Clean Code violations."""
    try:
        tree = ast.parse(source, filename=context.path)
    except SyntaxError as exc:
        line_no = exc.lineno or 1
        return [_make_violation(context, (line_no, "<module>", "swallowed-exception", f"SyntaxError prevents parsing: {exc.msg}"))]

    violations: list[Violation] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            violations.extend(_check_py_function(context, node))
        elif isinstance(node, ast.ClassDef):
            violations.extend(_check_py_class(context, node))
    return violations


def _split_params(raw_params: str) -> list[str]:
    stripped = raw_params.strip()
    if not stripped:
        return []
    parts: list[str] = []
    depth = 0
    start = 0
    for idx, ch in enumerate(stripped):
        if ch in "([<":
            depth += 1
        elif ch in ")]>":
            depth = max(0, depth - 1)
        elif ch == "," and depth == 0:
            parts.append(stripped[start:idx].strip())
            start = idx + 1
    parts.append(stripped[start:].strip())
    return [p for p in parts if p]


def _scan_brace_body(context: CheckContext, start_idx: int, func_name: str) -> tuple[int, list[Violation]]:
    violations: list[Violation] = []
    depth = 0
    effective_lines = 0
    max_depth = 0
    deep_line = start_idx + 1
    idx = start_idx

    while idx < len(context.lines):
        line = context.lines[idx]
        stripped = line.strip()
        if idx > start_idx and stripped and not stripped.startswith("//") and depth > 0:
            effective_lines += 1
        depth += line.count("{") - line.count("}")
        if depth - 1 > max_depth:
            max_depth = depth - 1
            deep_line = idx + 1
        if EMPTY_CATCH_RE.search(line):
            violations.append(_make_violation(context, (idx + 1, func_name, "swallowed-exception", "Empty catch block swallows error.")))
        if depth <= 0 and idx >= start_idx:
            break
        idx += 1

    if effective_lines > context.thresholds.max_func_lines:
        msg = f"Function has {effective_lines} effective lines (limit {context.thresholds.max_func_lines})."
        violations.append(_make_violation(context, (start_idx + 1, func_name, "function-too-long", msg)))
    if max_depth > context.thresholds.max_nesting:
        msg = f"Nesting depth {max_depth} exceeds limit of {context.thresholds.max_nesting}."
        violations.append(_make_violation(context, (deep_line, func_name, "deep-nesting", msg)))
    return idx, violations


def analyze_brace_file(context: CheckContext) -> list[Violation]:
    """Analyze one brace-delimited source file using lightweight structural heuristics."""
    violations: list[Violation] = []
    idx = 0
    while idx < len(context.lines):
        line = context.lines[idx]
        match = BRACE_FUNC_RE.match(line)
        if not match:
            idx += 1
            continue
        func_name = match.group(1) or match.group(2) or "<anonymous>"
        params = _split_params(match.group(BRACE_PARAMS_GROUP))
        if len(params) > context.thresholds.max_args:
            msg = f"{len(params)} arguments exceeds limit of {context.thresholds.max_args}."
            violations.append(_make_violation(context, (idx + 1, func_name, "too-many-args", msg)))
        for param in params:
            if BRACE_FLAG_RE.search(param):
                msg = f"Parameter '{param}' acts as a boolean flag."
                violations.append(_make_violation(context, (idx + 1, func_name, "flag-argument", msg)))
        end_idx, body_violations = _scan_brace_body(context, idx, func_name)
        violations.extend(body_violations)
        idx = end_idx + 1
    return violations


def _is_excluded(path: Path, excludes: list[str]) -> bool:
    if any(part in SKIP_DIRS for part in path.parts):
        return True
    path_str = str(path)
    return any(pattern in path_str for pattern in excludes)


def collect_source_files(raw_paths: list[str | Path], excludes: list[str] | None = None) -> list[Path]:
    """Collect supported source files from files or directories."""
    exclude_list = excludes or []
    files: list[Path] = []
    for raw in raw_paths:
        target = Path(raw)
        if not target.exists():
            raise FileNotFoundError(str(raw))
        if target.is_file():
            if target.suffix in SUPPORTED_EXTS and not _is_excluded(target, exclude_list):
                files.append(target)
            continue
        for candidate in sorted(target.rglob("*")):
            if candidate.is_file() and candidate.suffix in SUPPORTED_EXTS and not _is_excluded(candidate, exclude_list):
                files.append(candidate)
    return files


def check_paths(raw_paths: list[str | Path], thresholds: Thresholds, excludes: list[str] | None = None) -> list[Violation]:
    """Check all supported files under raw_paths and return sorted violations."""
    files = collect_source_files(raw_paths, excludes)
    violations: list[Violation] = []
    for file_path in files:
        source = file_path.read_text(encoding="utf-8")
        context = CheckContext(path=str(file_path), lines=tuple(source.splitlines()), thresholds=thresholds)
        if file_path.suffix in PYTHON_EXTS:
            violations.extend(analyze_python(context, source))
        else:
            violations.extend(analyze_brace_file(context))
    return sorted(violations, key=lambda item: (item.path, item.line, item.rule_id))


def _resolve_color_mode(color_mode: str) -> str:
    if color_mode == "always":
        return "always"
    if color_mode == "never":
        return "never"
    return "always" if sys.stdout.isatty() else "never"


def format_human_report(violations: list[Violation], files_checked: int, color_mode: str) -> str:
    """Format violations with highlighted source lines and Uncle Bob references."""
    active_color = _resolve_color_mode(color_mode) == "always"
    red = ANSI_RED if active_color else ""
    yellow = ANSI_YELLOW if active_color else ""
    cyan = ANSI_CYAN if active_color else ""
    bold = ANSI_BOLD if active_color else ""
    reset = ANSI_RESET if active_color else ""

    if not violations:
        return f"{bold}CLEAN CODE PASS:{reset} {files_checked} file(s) checked, 0 violations."

    blocks: list[str] = []
    for item in violations:
        rule = RULES[item.rule_id]
        header = f"{red}{bold}[{item.rule_id}]{reset} {item.path}:{item.line} ({cyan}{item.symbol}{reset})"
        snippet = f"  {yellow}>>> {item.line:>4} | {item.snippet_line}{reset}"
        uncle_bob = f"  Uncle Bob: {rule.chapter} - {rule.principle}"
        detail = f"  Problem:   {item.message}"
        fix_line = f"  Fix:       {rule.fix_hint}"
        blocks.append("\n".join((header, snippet, uncle_bob, detail, fix_line)))

    summary = f"{red}{bold}CLEAN CODE FAIL:{reset} {len(violations)} violation(s) in {files_checked} file(s)."
    blocks.append(summary)
    return "\n\n".join(blocks)


def format_json_report(violations: list[Violation], files_checked: int) -> str:
    """Format violations as machine-readable JSON."""
    records = []
    for item in violations:
        rule = RULES[item.rule_id]
        records.append({
            "path": item.path,
            "line": item.line,
            "symbol": item.symbol,
            "rule_id": item.rule_id,
            "chapter": rule.chapter,
            "principle": rule.principle,
            "message": item.message,
            "fix_hint": rule.fix_hint,
            "snippet_line": item.snippet_line,
        })
    payload = {
        "files_checked": files_checked,
        "violation_count": len(records),
        "violations": records,
    }
    return json.dumps(payload, indent=2)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Check code against Uncle Bob Clean Code rules.")
    parser.add_argument("paths", nargs="+", help="Source files or directories to check.")
    parser.add_argument("--json", action="store_true", dest="json_output", help="Emit JSON output.")
    parser.add_argument("--color", choices=("auto", "always", "never"), default="auto", help="ANSI color mode.")
    parser.add_argument("--max-func-lines", type=int, default=DEFAULT_MAX_FUNC_LINES)
    parser.add_argument("--max-args", type=int, default=DEFAULT_MAX_ARGS)
    parser.add_argument("--max-nesting", type=int, default=DEFAULT_MAX_NESTING)
    parser.add_argument("--max-class-methods", type=int, default=DEFAULT_MAX_CLASS_METHODS)
    parser.add_argument("--max-class-lines", type=int, default=DEFAULT_MAX_CLASS_LINES)
    parser.add_argument("--exclude", action="append", default=[], help="Substring path pattern to skip.")
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint returning 0 (pass), 1 (violations), or 2 (error)."""
    args = _build_parser().parse_args(argv)
    thresholds = Thresholds(
        max_func_lines=args.max_func_lines,
        max_args=args.max_args,
        max_nesting=args.max_nesting,
        max_class_methods=args.max_class_methods,
        max_class_lines=args.max_class_lines,
    )
    try:
        files = collect_source_files(args.paths, args.exclude)
    except FileNotFoundError as exc:
        print(f"ERROR: path not found: {exc}", file=sys.stderr)
        return EXIT_ERROR

    if not files:
        print("ERROR: no supported source files found.", file=sys.stderr)
        return EXIT_ERROR

    violations = check_paths(args.paths, thresholds, args.exclude)
    if args.json_output:
        print(format_json_report(violations, len(files)))
    else:
        print(format_human_report(violations, len(files), args.color))
    return EXIT_VIOLATIONS if violations else EXIT_PASS


if __name__ == "__main__":
    raise SystemExit(main())
