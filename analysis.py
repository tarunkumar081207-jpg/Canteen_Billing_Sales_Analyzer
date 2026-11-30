import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def run_analysis(filename="sales.csv"):
    if not os.path.exists(filename):
        print("No sales file found. Complete an order first.")
        return

    df = pd.read_csv(filename)
    if df.empty:
        print("Sales file is empty.")
        return

    # Data cleaning: convert values, fill missing data, remove duplicates
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df["total"] = pd.to_numeric(df["total"], errors="coerce")
    df = df.drop_duplicates()
    df["quantity"] = df["quantity"].fillna(0)
    df["unit_price"] = df["unit_price"].fillna(0)
    df["total"] = df["total"].fillna(df["quantity"] * df["unit_price"])
    df = df[df["quantity"] > 0]

    if df.empty:
        print("No valid sales records to analyze.")
        return

    # Filter and group data
    daily = df.groupby("date", as_index=False)["total"].sum()
    category_sales = df.groupby("category")["total"].sum()
    hour_data = df.copy()
    hour_data["hour"] = pd.to_datetime(hour_data["time"], format="%H:%M:%S",
                                       errors="coerce").dt.hour
    peak_hours = hour_data.groupby("hour")["total"].sum()

    # NumPy statistics
    values = df["total"].to_numpy()
    average = np.mean(values)
    std_dev = np.std(values)

    # Chart 1: daily revenue line chart
    plt.figure()
    plt.plot(daily["date"], daily["total"], marker="o")
    plt.title("Daily Revenue")
    plt.xlabel("Date")
    plt.ylabel("Revenue (₹)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("daily_revenue.png")
    plt.close()

    # Chart 2: category pie chart
    plt.figure()
    category_sales.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Sales by Category")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("category_sales.png")
    plt.close()

    # Chart 3: peak-hour bar chart
    plt.figure()
    peak_hours.plot(kind="bar")
    plt.title("Revenue by Hour")
    plt.xlabel("Hour of Day")
    plt.ylabel("Revenue (₹)")
    plt.tight_layout()
    plt.savefig("peak_hours.png")
    plt.close()

    top_items = df.groupby("item")["quantity"].sum().sort_values(ascending=False)
    sorted_items = sorted(top_items.items(), key=lambda pair: pair[1], reverse=True)
    best_seller = sorted_items[0][0]
    peak_hour = int(peak_hours.idxmax()) if not peak_hours.empty else -1

    insights = [
        "CANTEEN SALES INSIGHTS",
        f"Total revenue: ₹{df['total'].sum():.2f}",
        f"Average sale line value: ₹{average:.2f}",
        f"Standard deviation: ₹{std_dev:.2f}",
        f"Best-selling item: {best_seller}",
        f"Peak sales hour: {peak_hour}:00",
        f"Total records analyzed: {len(df)}",
        "",
        "Charts created: daily_revenue.png, category_sales.png, peak_hours.png"
    ]
    with open("insights.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(insights))
    print("\n".join(insights))
    print("\nCharts and insights saved in the project folder.")
