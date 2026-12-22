#!/usr/bin/env python3
"""Unit tests for check_clean_code.py (Uncle Bob Clean Code linter)."""

import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import check_clean_code as ccc  # noqa: E402

SCRIPT_PATH = SCRIPTS_DIR / "check_clean_code.py"
LONG_BODY_LINES = 35
OK_BODY_LINES = 30
GOD_CLASS_METHODS = 12
OK_CLASS_METHODS = 10
EXPECTED_JSON_EXIT_VIOLATION = 1
EXPECTED_EXIT_ERROR = 2


class _CleanCodeTestBase(unittest.TestCase):
    """Shared helpers for Clean Code linter tests."""

    def _write_temp_file(self, directory: str, name: str, content: str) -> Path:
        file_path = Path(directory) / name
        file_path.write_text(content, encoding="utf-8")
        return file_path

    def _run_check(self, name: str, content: str) -> list[ccc.Violation]:
        with tempfile.TemporaryDirectory() as tmpdir:
            target = self._write_temp_file(tmpdir, name, content)
            thresholds = ccc.Thresholds()
            return ccc.check_paths([target], thresholds)

    def _rule_ids(self, violations: list[ccc.Violation]) -> list[str]:
        return [item.rule_id for item in violations]


class TestPythonCleanCodeRules(_CleanCodeTestBase):
    """Tests for Python AST Uncle Bob Clean Code rules."""

    def test_function_too_long(self) -> None:
        long_lines = "\n".join(f"    total += {idx % 2}" for idx in range(LONG_BODY_LINES))
        bad_code = f"def compute_total(seed):\n    total = seed\n{long_lines}\n    return total\n"
        bad_violations = self._run_check("sample.py", bad_code)
        self.assertIn("function-too-long", self._rule_ids(bad_violations))

        ok_lines = "\n".join("    total += 1" for _ in range(OK_BODY_LINES - 2))
        ok_code = f"def compute_ok(seed):\n    total = seed\n{ok_lines}\n    return total\n"
        ok_violations = self._run_check("ok.py", ok_code)
        self.assertNotIn("function-too-long", self._rule_ids(ok_violations))

    def test_too_many_args(self) -> None:
        bad_code = (
            "def create_order(user_id, item_id, qty, coupon):\n"
            "    return (user_id, item_id, qty, coupon)\n"
        )
        self.assertIn("too-many-args", self._rule_ids(self._run_check("args.py", bad_code)))

        ok_code = (
            "class OrderService:\n"
            "    def create_order(self, user_id, item_id, qty):\n"
            "        return (user_id, item_id, qty)\n"
        )
        self.assertNotIn("too-many-args", self._rule_ids(self._run_check("ok_args.py", ok_code)))

    def test_flag_argument(self) -> None:
        bool_default = "def render_page(page_id, preview=False):\n    return page_id\n"
        bool_type = "def render_item(item_id, verbose: bool):\n    return item_id\n"
        bool_prefix = "def save_user(user_id, is_admin):\n    return user_id\n"
        ok_code = "def render_mode(page_id, mode):\n    return (page_id, mode)\n"

        self.assertIn("flag-argument", self._rule_ids(self._run_check("f1.py", bool_default)))
        self.assertIn("flag-argument", self._rule_ids(self._run_check("f2.py", bool_type)))
        self.assertIn("flag-argument", self._rule_ids(self._run_check("f3.py", bool_prefix)))
        self.assertNotIn("flag-argument", self._rule_ids(self._run_check("f4.py", ok_code)))

    def test_deep_nesting(self) -> None:
        bad_code = (
            "def check_items(items):\n"
            "    if items:\n"
            "        for item in items:\n"
            "            if item:\n"
            "                while item:\n"
            "                    return item\n"
            "    return None\n"
        )
        ok_code = (
            "def check_shallow(items):\n"
            "    if items:\n"
            "        for item in items:\n"
            "            if item:\n"
            "                return item\n"
            "    return None\n"
        )
        self.assertIn("deep-nesting", self._rule_ids(self._run_check("nest.py", bad_code)))
        self.assertNotIn("deep-nesting", self._rule_ids(self._run_check("ok_nest.py", ok_code)))

    def test_non_descriptive_name(self) -> None:
        short_fn = "def f(value):\n    return value\n"
        short_param = "def normalize_value(v):\n    return v\n"
        placeholder_fn = "def process_data(record):\n    return record\n"
        ok_coords = "def scale_point(x, y, z):\n    return (x, y, z)\n"

        self.assertIn("non-descriptive-name", self._rule_ids(self._run_check("n1.py", short_fn)))
        self.assertIn("non-descriptive-name", self._rule_ids(self._run_check("n2.py", short_param)))
        self.assertIn("non-descriptive-name", self._rule_ids(self._run_check("n3.py", placeholder_fn)))
        self.assertNotIn("non-descriptive-name", self._rule_ids(self._run_check("n4.py", ok_coords)))

    def test_magic_number(self) -> None:
        bad_code = "def apply_fee(amount):\n    return amount * 42\n"
        ok_code = (
            "MAX_RETRIES = 5\n"
            "def check_limit(count, enabled=True):\n"
            "    if enabled and count in (-1, 0, 1, 2):\n"
            "        return MAX_RETRIES\n"
            "    return 0\n"
        )
        self.assertIn("magic-number", self._rule_ids(self._run_check("m1.py", bad_code)))
        self.assertNotIn("magic-number", self._rule_ids(self._run_check("m2.py", ok_code)))

    def test_swallowed_exception(self) -> None:
        bare_except = "def load_cfg():\n    try:\n        return 1\n    except:\n        return 0\n"
        pass_except = "def read_cfg():\n    try:\n        return 1\n    except Exception:\n        pass\n"
        ok_except = "def parse_cfg():\n    try:\n        return 1\n    except ValueError:\n        raise\n"

        self.assertIn("swallowed-exception", self._rule_ids(self._run_check("e1.py", bare_except)))
        self.assertIn("swallowed-exception", self._rule_ids(self._run_check("e2.py", pass_except)))
        self.assertNotIn("swallowed-exception", self._rule_ids(self._run_check("e3.py", ok_except)))

    def test_god_class(self) -> None:
        bad_methods = "\n".join(
            f"    def step_{idx}(self):\n        return {idx % 2}\n"
            for idx in range(GOD_CLASS_METHODS)
        )
        ok_methods = "\n".join(
            f"    def step_{idx}(self):\n        return {idx % 2}\n"
            for idx in range(OK_CLASS_METHODS)
        )
        bad_code = f"class MegaService:\n{bad_methods}"
        ok_code = f"class FocusedService:\n{ok_methods}"

        self.assertIn("god-class", self._rule_ids(self._run_check("c1.py", bad_code)))
        self.assertNotIn("god-class", self._rule_ids(self._run_check("c2.py", ok_code)))


class TestBraceAndCliCleanCode(_CleanCodeTestBase):
    """Tests for brace-language checks, CLI output formatting, and exit codes."""

    def test_brace_languages(self) -> None:
        ts_code = (
            "function saveUser(userId: string, name: string, role: string, isAdmin: boolean) {\n"
            "  try {\n"
            "    if (userId) {\n"
            "      for (const ch of name) {\n"
            "        if (ch) {\n"
            "          if (role) {\n"
            "            return ch;\n"
            "          }\n"
            "        }\n"
            "      }\n"
            "    }\n"
            "  } catch (err) {}\n"
            "}\n"
        )
        ts_rules = self._rule_ids(self._run_check("sample.ts", ts_code))
        self.assertIn("too-many-args", ts_rules)
        self.assertIn("flag-argument", ts_rules)
        self.assertIn("deep-nesting", ts_rules)
        self.assertIn("swallowed-exception", ts_rules)

        go_long_lines = "\n".join("\ttotal += 1" for _ in range(LONG_BODY_LINES))
        go_code = f"func sumItems(seed int) int {{\n\ttotal := seed\n{go_long_lines}\n\treturn total\n}}\n"
        go_rules = self._rule_ids(self._run_check("sample.go", go_code))
        self.assertIn("function-too-long", go_rules)

    def test_cli_human_and_json_outputs(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            bad_file = self._write_temp_file(tmpdir, "bad.py", "def f(a):\n    return a * 42\n")
            human_buf = io.StringIO()
            with redirect_stdout(human_buf):
                bad_exit = ccc.main([str(bad_file), "--color", "always"])
            human_out = human_buf.getvalue()
            self.assertEqual(bad_exit, EXPECTED_JSON_EXIT_VIOLATION)
            self.assertIn(">>>", human_out)
            self.assertIn("\x1b[", human_out)
            self.assertIn("Uncle Bob:", human_out)
            self.assertIn("Fix:", human_out)

            json_buf = io.StringIO()
            with redirect_stdout(json_buf):
                json_exit = ccc.main([str(bad_file), "--json"])
            self.assertEqual(json_exit, EXPECTED_JSON_EXIT_VIOLATION)
            payload = json.loads(json_buf.getvalue())
            self.assertEqual(payload["files_checked"], 1)
            self.assertGreaterEqual(payload["violation_count"], 1)
            first = payload["violations"][0]
            for key in ("path", "line", "symbol", "rule_id", "chapter", "principle", "message", "fix_hint", "snippet_line"):
                self.assertIn(key, first)

    def test_cli_exit_codes(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            clean_file = self._write_temp_file(tmpdir, "clean.py", "def double_value(value):\n    return value * 2\n")
            empty_dir = Path(tmpdir) / "empty"
            empty_dir.mkdir()

            clean_proc = subprocess.run(
                [sys.executable, str(SCRIPT_PATH), str(clean_file)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(clean_proc.returncode, 0)

            empty_proc = subprocess.run(
                [sys.executable, str(SCRIPT_PATH), str(empty_dir)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(empty_proc.returncode, EXPECTED_EXIT_ERROR)


if __name__ == "__main__":
    unittest.main()
