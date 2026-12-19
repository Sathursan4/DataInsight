import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style="whitegrid")

def make_figure(df, key):
    plt.rcParams.update({"figure.facecolor":"#171c25","axes.facecolor":"#171c25","axes.edgecolor":"#647084","axes.labelcolor":"#d8dee9","xtick.color":"#c1cad6","ytick.color":"#c1cad6","text.color":"#eef2f7","grid.color":"#303a49","savefig.facecolor":"#171c25"})
    fig, ax = plt.subplots(figsize=(7.0, 3.7), constrained_layout=True)
    d = df.copy()

    if key in ("daily_sales", "monthly_sales"):
        d = d.dropna(subset=["Date", "Total"])
        d["Period"] = d["Date"].dt.to_period("D" if key == "daily_sales" else "M").dt.to_timestamp()
        series = d.groupby("Period")["Total"].sum().sort_index()
        ax.plot(series.index, series.values, marker="o", linewidth=2)
        ax.set_xlabel("Date" if key == "daily_sales" else "Month")
        ax.set_ylabel("Sales")
        ax.tick_params(axis="x", rotation=35)
    elif key == "total_kde":
        vals = d["Total"].dropna()
        sns.kdeplot(x=vals, fill=True, ax=ax)
        ax.set_xlabel("Transaction total")
        ax.set_ylabel("Density")
    elif key == "product_bar":
        s = d.groupby("Product line")["Total"].sum().sort_values()
        s.plot(kind="barh", ax=ax)
        ax.set_xlabel("Sales")
        ax.set_ylabel("")
    elif key == "product_donut":
        s = d.groupby("Product line")["Total"].sum().sort_values(ascending=False)
        ax.pie(s.values, labels=s.index, autopct="%1.1f%%", startangle=90,
               wedgeprops={"width": 0.42})
        ax.set_ylabel("")
    elif key == "product_box":
        sns.boxplot(data=d, x="Product line", y="Total", ax=ax)
        ax.tick_params(axis="x", rotation=25)
    elif key == "branch_bar":
        s = d.groupby("Branch")["Total"].sum().sort_values()
        s.plot(kind="bar", ax=ax)
        ax.set_ylabel("Sales")
    elif key == "branch_product_heatmap":
        pivot = d.pivot_table(index="Branch", columns="Product line", values="Total",
                              aggfunc="sum", fill_value=0)
        sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu", ax=ax)
        ax.set_xlabel("Product line")
    elif key == "branch_box":
        sns.boxplot(data=d, x="Branch", y="Total", ax=ax)
    elif key == "customer_count":
        sns.countplot(data=d, x="Customer type", order=d["Customer type"].value_counts().index, ax=ax)
        ax.set_ylabel("Transactions")
    elif key == "customer_violin":
        sns.violinplot(data=d, x="Customer type", y="Total", inner="quartile", ax=ax)
    elif key == "gender_stacked":
        tab = pd.crosstab(d["Customer type"], d["Gender"])
        tab.plot(kind="bar", stacked=True, ax=ax)
        ax.set_ylabel("Rows")
        ax.tick_params(axis="x", rotation=0)
    elif key == "payment_donut":
        counts = d["Payment"].value_counts()
        ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90,
               wedgeprops={"width": 0.42})
    elif key == "payment_branch":
        tab = d.pivot_table(index="Payment", columns="Branch", values="Total",
                            aggfunc="sum", fill_value=0)
        tab.plot(kind="bar", ax=ax)
        ax.set_ylabel("Sales")
        ax.tick_params(axis="x", rotation=20)
    elif key == "rating_hist":
        # Ratings are discrete/bounded, so a histogram is clearer than KDE by default.
        sns.histplot(data=d, x="Rating", bins=10, discrete=False, ax=ax)
        ax.set_ylabel("Frequency")
    elif key == "rating_product_box":
        sns.boxplot(data=d, x="Product line", y="Rating", ax=ax)
        ax.tick_params(axis="x", rotation=25)

    ax.set_title("")
    fig.suptitle({
        "daily_sales":"Daily sales trend", "monthly_sales":"Monthly sales comparison",
        "total_kde":"Transaction value distribution", "product_bar":"Sales by product line",
        "product_donut":"Product-line sales share", "product_box":"Transaction values by product line",
        "branch_bar":"Sales by branch", "branch_product_heatmap":"Branch × product-line sales",
        "branch_box":"Transaction values by branch", "customer_count":"Transactions by customer type",
        "customer_violin":"Spending by customer type", "gender_stacked":"Gender by customer type",
        "payment_donut":"Payment method distribution", "payment_branch":"Sales by payment method and branch",
        "rating_hist":"Rating distribution", "rating_product_box":"Ratings by product line"
    }.get(key, key), fontsize=13)
    return fig
