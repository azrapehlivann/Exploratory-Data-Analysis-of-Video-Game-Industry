# data_processing.py

import pandas as pd


class VideoGameDataProcessor:
    """
    Loads and minimally prepares the Video Games dataset.
    We keep processing intentionally light to avoid changing any plot outcomes.
    """

    def __init__(self, data_path: str):
        # Store the path of the Excel file
        self.data_path = data_path
        # DataFrame will be stored after loading
        self.df = None

    def load(self):
        """Load the Excel dataset into a pandas DataFrame."""
        self.df = pd.read_excel(self.data_path)
        return self

    def basic_eda_print(self):
        """
        Print descriptive statistics exactly like the original 'eda' script.
        This helps quick inspection of numeric columns.
        """
        self._ensure_df()
        print(self.df.describe())
        return self

    def get_df(self) -> pd.DataFrame:
        """Return the loaded DataFrame."""
        self._ensure_df()
        return self.df

    def _ensure_df(self):
        """Internal safety check to ensure df exists."""
        if self.df is None:
            raise ValueError("DataFrame not loaded. Call .load() first.")
