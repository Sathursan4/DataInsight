"""Canonical column names and lightweight case-insensitive matching.

Version 1 intentionally supports the documented names (case-insensitive).
Flexible aliases/manual mapping can be added in a later release.
"""
SUPPORTED_COLUMNS = {
    "Invoice ID": "text",
    "Branch": "category",
    "City": "category",
    "Customer type": "category",
    "Gender": "category",
    "Product line": "category",
    "Unit price": "number",
    "Quantity": "number",
    "Tax 5%": "number",
    "Total": "number",
    "Date": "date",
    "Time": "time",
    "Payment": "category",
    "cogs": "number",
    "gross margin percentage": "number",
    "gross income": "number",
    "Rating": "number",
}

def normalize_columns(df):
    lookup = {str(col).strip().casefold(): col for col in df.columns}
    rename = {}
    for canonical in SUPPORTED_COLUMNS:
        actual = lookup.get(canonical.casefold())
        if actual is not None and actual != canonical:
            rename[actual] = canonical
    return df.rename(columns=rename)
