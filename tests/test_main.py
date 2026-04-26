import importlib.util
import sys
import unittest
from pathlib import Path
from unittest.mock import patch


MODULE_PATH = Path(__file__).resolve().parents[1] / "src" / "main.py"
SPEC = importlib.util.spec_from_file_location("app_main", MODULE_PATH)
main_module = importlib.util.module_from_spec(SPEC)
sys.modules["app_main"] = main_module
sys.path.insert(0, str(MODULE_PATH.parent))
SPEC.loader.exec_module(main_module)


class TestMainWorkflow(unittest.TestCase):
    def test_main_delegates_to_chapter1_workflow(self):
        with patch.object(main_module, "run_chapter1_workflow") as mock_run_chapter1_workflow, \
             patch("builtins.print") as mock_print:
            main_module.main()

        mock_run_chapter1_workflow.assert_called_once_with(ticker="AAPL")
        mock_print.assert_any_call("Welcome to GenAI trading!")
        mock_print.assert_any_call("Ready to analyze markets and make predictions.")

    def test_main_still_prints_intro_if_workflow_raises(self):
        with patch.object(main_module, "run_chapter1_workflow", side_effect=RuntimeError("boom")), \
             patch("builtins.print") as mock_print:
            with self.assertRaises(RuntimeError):
                main_module.main()

        mock_print.assert_any_call("Welcome to GenAI trading!")
        mock_print.assert_any_call("Ready to analyze markets and make predictions.")


if __name__ == "__main__":
    unittest.main()
