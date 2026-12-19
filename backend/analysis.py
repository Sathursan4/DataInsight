import pandas as pd
from backend.data_validator import prepare_dataframe

def _valid(df, columns, min_rows=2):
    return all(c in df.columns for c in columns) and len(df[columns].dropna()) >= min_rows

def build_analysis(df):
    """Return clean data, KPI values, and chart availability grouped by topic."""
    data = prepare_dataframe(df)
    total = data["Total"].dropna() if "Total" in data else pd.Series(dtype=float)
    invoice_count = (data["Invoice ID"].nunique() if "Invoice ID" in data
                     else len(data))
    kpis = {
        "Rows": len(data),
        "Transactions": int(invoice_count),
        "Total sales": float(total.sum()) if len(total) else None,
        "Average transaction": float(total.mean()) if len(total) else None,
    }

    # Each chart has its own requirements. A missing field never blocks other charts.
    chart_defs = [
        ("Sales Performance", "Daily sales trend", "daily_sales", ["Date", "Total"]),
        ("Sales Performance", "Monthly sales comparison", "monthly_sales", ["Date", "Total"]),
        ("Sales Performance", "Transaction value distribution", "total_kde", ["Total"]),
        ("Product Performance", "Sales by product line", "product_bar", ["Product line", "Total"]),
        ("Product Performance", "Product-line sales share", "product_donut", ["Product line", "Total"]),
        ("Product Performance", "Transaction values by product line", "product_box", ["Product line", "Total"]),
        ("Branch & Location", "Sales by branch", "branch_bar", ["Branch", "Total"]),
        ("Branch & Location", "Branch × product-line sales", "branch_product_heatmap", ["Branch", "Product line", "Total"]),
        ("Branch & Location", "Transaction values by branch", "branch_box", ["Branch", "Total"]),
        ("Customer Analysis", "Transactions by customer type", "customer_count", ["Customer type"]),
        ("Customer Analysis", "Spending by customer type", "customer_violin", ["Customer type", "Total"]),
        ("Customer Analysis", "Gender by customer type", "gender_stacked", ["Customer type", "Gender"]),
        ("Payment Analysis", "Payment method distribution", "payment_donut", ["Payment"]),
        ("Payment Analysis", "Sales by payment method and branch", "payment_branch", ["Payment", "Branch", "Total"]),
        ("Customer Satisfaction", "Rating distribution", "rating_hist", ["Rating"]),
        ("Customer Satisfaction", "Ratings by product line", "rating_product_box", ["Rating", "Product line"]),
    ]

    groups = {}
    for group, title, key, columns in chart_defs:
        groups.setdefault(group, [])
        ok = _valid(data, columns, min_rows=2)
        reason = ""
        if ok:
            subset = data[columns].dropna()
            if key in ("daily_sales", "monthly_sales") and subset["Date"].nunique() < 2:
                ok, reason = False, "At least two distinct dates are needed."
            elif key in ("total_kde",) and subset["Total"].nunique() < 2:
                ok, reason = False, "The numeric values do not vary enough for a density curve."
            elif key in ("product_bar", "product_donut", "product_box") and subset["Product line"].nunique() < 2:
                ok, reason = False, "At least two product-line categories are needed."
            elif key in ("branch_bar", "branch_box") and subset["Branch"].nunique() < 2:
                ok, reason = False, "At least two branches are needed."
            elif key == "branch_product_heatmap" and (subset["Branch"].nunique() < 2 or subset["Product line"].nunique() < 2):
                ok, reason = False, "At least two branches and two product lines are needed."
            elif key in ("customer_count", "customer_violin") and subset["Customer type"].nunique() < 2:
                ok, reason = False, "At least two customer types are needed."
            elif key == "gender_stacked" and (subset["Customer type"].nunique() < 2 or subset["Gender"].nunique() < 2):
                ok, reason = False, "Multiple customer types and gender categories are needed."
            elif key == "payment_donut" and subset["Payment"].nunique() < 2:
                ok, reason = False, "At least two payment methods are needed."
            elif key == "payment_branch" and (subset["Payment"].nunique() < 2 or subset["Branch"].nunique() < 2):
                ok, reason = False, "Multiple payment methods and branches are needed."
            elif key == "rating_product_box" and subset["Product line"].nunique() < 2:
                ok, reason = False, "At least two product lines are needed."
        else:
            missing = [c for c in columns if c not in data.columns]
            reason = ("Missing columns: " + ", ".join(missing)) if missing else "Not enough valid rows."
        groups[group].append({
            "title": title, "key": key, "columns": columns,
            "available": bool(ok), "reason": reason
        })

    for group, charts in groups.items():
        available = sum(1 for c in charts if c["available"])
        status = "Available" if available == len(charts) else (
            "Partially available" if available else "Insufficient data"
        )
        groups[group] = {"charts": charts, "available_count": available,
                         "total_count": len(charts), "status": status}
    return data, kpis, groups
