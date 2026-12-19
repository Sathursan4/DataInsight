import pandas as pd
from utils.column_mapping import SUPPORTED_COLUMNS

def validate_dataframe(df):
    if df is None or df.empty:
        raise ValueError("The CSV has no data rows.")
    if len(df.columns) == 0:
        raise ValueError("No columns were found in the CSV.")
    supported = [c for c in df.columns if c in SUPPORTED_COLUMNS]
    if not supported:
        expected = ", ".join(SUPPORTED_COLUMNS.keys())
        raise ValueError(
            "No supported columns were detected. Please use at least one documented "
            f"column name. Supported names include: {expected}"
        )
    return {
        "row_count": len(df),
        "column_count": len(df.columns),
        "recognized_columns": supported,
        "unrecognized_columns": [c for c in df.columns if c not in SUPPORTED_COLUMNS],
    }

def prepare_dataframe(df):
    """Convert recognized fields safely; bad individual values become missing."""
    data = df.copy()
    numeric = ["Unit price", "Quantity", "Tax 5%", "Total", "cogs",
               "gross margin percentage", "gross income", "Rating"]
    for col in numeric:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")
    if "Date" in data.columns:
        data["Date"] = pd.to_datetime(data["Date"], errors="coerce", dayfirst=False)
    return data
