"""SDK-free tests for resolving HOOPS_AI_TUTORIALS_DIR (and its deprecated name).

Run from the repository root with either:
    python -m pytest webapi/tests
    python -m unittest discover -s webapi/tests
"""

import importlib
import logging
import os
import pathlib
import sys
import types
import unittest
from unittest import mock

WEBAPI_DIR = pathlib.Path(__file__).resolve().parents[1]
if str(WEBAPI_DIR) not in sys.path:
    sys.path.insert(0, str(WEBAPI_DIR))

# core.py imports numpy and fastapi at module level but these tests do not use
# them; stub them when they are not installed so the tests run anywhere.
for _name in ("numpy", "fastapi"):
    try:
        importlib.import_module(_name)
    except ImportError:
        _stub = types.ModuleType(_name)
        if _name == "fastapi":
            _stub.UploadFile = object
        sys.modules[_name] = _stub

import core  # noqa: E402

NEW = core.TUTORIALS_DIR_ENV
OLD = core.LEGACY_TUTORIALS_DIR_ENV


class TutorialsDirTests(unittest.TestCase):
    def setUp(self):
        core._legacy_tutorials_dir_warned = False
        env = {k: v for k, v in os.environ.items() if k not in (NEW, OLD)}
        patcher = mock.patch.dict(os.environ, env, clear=True)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_new_name_wins_over_old_without_warning(self):
        os.environ[NEW] = "/new"
        os.environ[OLD] = "/old"
        with self.assertNoLogs(core.logger, level=logging.WARNING):
            self.assertEqual(core.get_tutorials_dir(), pathlib.Path("/new"))

    def test_old_name_used_when_new_is_unset_or_empty_and_warns_once(self):
        os.environ[NEW] = ""
        os.environ[OLD] = "/old"
        with self.assertLogs(core.logger, level=logging.WARNING) as logs:
            self.assertEqual(core.get_tutorials_dir(), pathlib.Path("/old"))
            self.assertEqual(core.get_tutorials_dir(), pathlib.Path("/old"))
        self.assertEqual(len(logs.records), 1)
        self.assertIn(f"{OLD} is deprecated; use {NEW}", logs.output[0])

    def test_error_names_new_variable_when_neither_is_set(self):
        with self.assertRaises(RuntimeError) as ctx:
            core.get_tutorials_dir()
        self.assertIn(NEW, str(ctx.exception))
        self.assertNotIn(OLD, str(ctx.exception))


if __name__ == "__main__":
    unittest.main()
