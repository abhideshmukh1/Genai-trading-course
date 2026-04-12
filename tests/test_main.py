import importlib.util
import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import pandas as pd


MODULE_PATH = Path(__file__).resolve().parents[1] / "src" / "main.py"
SPEC = importlib.util.spec_from_file_location("app_main", MODULE_PATH)
main_module = importlib.util.module_from_spec(SPEC)
sys.modules["app_main"] = main_module
SPEC.loader.exec_module(main_module)


class TestMainWorkflow(unittest.TestCase):
    def test_main_downloads_data_and_draws_chart(self):
        sample_data = pd.DataFrame(
            {"Close": [100.0, 102.0, 101.5]},
            index=pd.date_range("2024-01-01", periods=3, freq="ME"),
        )

        with patch.object(main_module.yf, "download", return_value=sample_data) as mock_download, \
             patch.object(main_module, "pipeline", return_value=MagicMock()) as mock_pipeline, \
             patch.object(main_module.plt, "figure") as mock_figure, \
             patch.object(main_module.plt, "plot") as mock_plot, \
             patch.object(main_module.plt, "title") as mock_title, \
             patch.object(main_module.plt, "xlabel") as mock_xlabel, \
             patch.object(main_module.plt, "ylabel") as mock_ylabel, \
             patch.object(main_module.plt, "legend") as mock_legend, \
             patch.object(main_module.plt, "grid") as mock_grid, \
             patch.object(main_module.plt, "tight_layout") as mock_tight_layout, \
             patch.object(main_module.plt, "show") as mock_show, \
             patch("builtins.print") as mock_print:
            main_module.main()

        mock_download.assert_called_once_with("AAPL", period="10y", interval="1mo")
        mock_pipeline.assert_called_once_with("sentiment-analysis")
        mock_print.assert_any_call("Welcome to GenAI trading!")
        mock_print.assert_any_call("Ready to analyze markets and make predictions.")
        mock_figure.assert_called_once()
        mock_plot.assert_called_once()
        mock_title.assert_called_once()
        mock_xlabel.assert_called_once()
        mock_ylabel.assert_called_once()
        mock_legend.assert_called_once()
        mock_grid.assert_called_once()
        mock_tight_layout.assert_called_once()
        mock_show.assert_called_once()

    def test_main_handles_empty_data_without_plotting(self):
        empty_data = pd.DataFrame()

        with patch.object(main_module.yf, "download", return_value=empty_data) as mock_download, \
             patch.object(main_module, "pipeline", return_value=MagicMock()) as mock_pipeline, \
             patch.object(main_module.plt, "figure") as mock_figure, \
             patch.object(main_module.plt, "show") as mock_show, \
             patch("builtins.print") as mock_print:
            main_module.main()

        mock_download.assert_called_once_with("AAPL", period="10y", interval="1mo")
        mock_pipeline.assert_not_called()
        mock_print.assert_any_call("No price data available for ticker AAPL.")
        mock_figure.assert_not_called()
        mock_show.assert_not_called()


if __name__ == "__main__":
    unittest.main()
