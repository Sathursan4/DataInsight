import pandas as pd
from utils.column_mapping import normalize_columns

def load_csv(path):
    """Load CSV with common encoding fallbacks and normalize supported header casing."""
    errors = []
    for encoding in ("utf-8-sig", "utf-8", "latin-1"):
        try:
            frame = pd.read_csv(path, encoding=encoding)
            if frame.empty:
                raise ValueError("The CSV contains headers but no data rows.")
            frame.columns = [str(c).strip() for c in frame.columns]
            return normalize_columns(frame)
        except UnicodeDecodeError as exc:
            errors.append(str(exc))
    raise ValueError("Could not read this CSV. Please check its encoding and file format.")
