import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

print("Loading dataset...")
df = pd.read_csv("C:/Users/GUGULOTH/OneDrive/Desktop/bhanu/Task2_EDA/cleaned_amazon_sales_data_2025.csv")
df.columns = (
    df.columns
    .str.strip()
    .str.replace(" ", "_")
    .str.lower()
)
if "date" in df.columns:
    df["date"] = pd.to_datetime(df["date"],errors="coerce")

    if "month" not in df.columns:
        df["month"] = df["date"].dt.month_name()

    if "year" not in df.columns:
        df["year"] = df["date"].dt.year
print(df.head())
print(df.info())
print(df.describe())
conn = sqlite3.connect("amazon_sales.db")
df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False
)
print("SQL Business Questions:")
queries = {
"Q1: Revenue by Category":
"""
SELECT category,
SUM(total_sales) revenue
FROM sales
GROUP BY category
ORDER BY revenue DESC
""",

"Q2: Revenue by Product":
"""
SELECT product,
SUM(total_sales) revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC
""",

"Q3: Most Used Payment Method":
"""
SELECT payment_method,
COUNT(*) usage_count
FROM sales
GROUP BY payment_method
ORDER BY usage_count DESC
""",

"Q4: Revenue by Location":
"""
SELECT customer_location,
SUM(total_sales) revenue
FROM sales
GROUP BY customer_location
ORDER BY revenue DESC
""",

"Q5: Order Status":
"""
SELECT status,
COUNT(*) total_orders
FROM sales
GROUP BY status
ORDER BY total_orders DESC
""",

 "Q6: Average Sales by Category":
 """
SELECT category,
AVG(total_sales) AS avg_sales
FROM sales
GROUP BY category
ORDER BY avg_sales DESC
""",

"Q7: Monthly Revenue Trend":
"""
SELECT month,
SUM(total_sales) AS revenue
FROM sales
GROUP BY month
ORDER BY revenue DESC
"""
}
for title, query in queries.items():
    print("\n", "="*50)
    print(title)
    print("="*50)

    result = pd.read_sql_query(
        query,
        conn
    )
    print(result)
print("\nGenerating Histogram for Total Sales...")
plt.figure(figsize=(8,5))
df["total_sales"].hist(bins=20)
plt.title("Distribution of Total Sales")
plt.xlabel("Total Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("histogram_total_sales.png")
plt.show()
plt.close()

print("\nGenerating Bar Chart for Sales by Category...")
category_sales = df.groupby("category")["total_sales"].sum()
plt.figure(figsize=(10,5))
category_sales.plot(kind="bar")
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()
plt.close()

print("\nGenerating Bar Chart for Sales by Product...")
product_sales = df.groupby("product")["total_sales"].sum()
plt.figure(figsize=(12,6))
product_sales.plot(kind="bar")
plt.title("Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("sales_by_product.png")
plt.show()
plt.close()

print("\nGenerating Bar Chart for Payment Methods...")
payment_counts = df["payment_method"].value_counts()
plt.figure(figsize=(8,5))
payment_counts.plot(kind="bar")
plt.title("Payment Method Usage")
plt.xlabel("Payment Method")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("payment_method_usage.png")
plt.show()
plt.close()

print("\nGenerating Pie Chart for Payment Methods...")
plt.figure(figsize=(8,8))
payment_counts.plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.ylabel("")
plt.title("Payment Method Distribution")
plt.tight_layout()
plt.savefig("payment_method_pie.png")
plt.show()
plt.close()

print("\nGenerating Monthly Sales Trend...")
month_order = [
    "January","February","March","April",
    "May","June","July","August",
    "September","October","November","December"
]

monthly_sales = (
    df.groupby("month")["total_sales"]
    .sum()
    .reindex(month_order)
)
plt.figure(figsize=(10,5))
monthly_sales.plot(
    kind="line",
       marker="o"
)
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.show()
plt.close()

print("\nGenerating Scatter Plot for Price vs Total Sales...")
plt.figure(figsize=(8,5))
plt.scatter(
    df["price"],
    df["total_sales"]
)
plt.title("Price vs Total Sales")
plt.xlabel("Price")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("scatter_price_sales.png")
plt.show()
plt.close()

print("\nGenerating Box Plot for Total Sales...")
plt.figure(figsize=(8,5))
plt.boxplot(
    df["total_sales"]
)
plt.title("Total Sales Box Plot")
plt.tight_layout()
plt.savefig("boxplot_total_sales.png")
plt.show()
plt.close()

print("\nGenerating Monthly Revenue Area Chart...")
if "month" in df.columns:
    monthly_sales.plot(
        kind="area",
        figsize=(10,5)
    )
    plt.title("Monthly Revenue Area Chart")
    plt.tight_layout()
    plt.savefig("area_chart_sales.png")
    plt.show()
    plt.close()

print("\nGenerating Revenue by Location...")
location_sales = (
    df.groupby("customer_location")
    ["total_sales"]
    .sum()
)
plt.figure(figsize=(10,6))
location_sales.plot(
    kind="barh"
)
plt.title("Revenue by Location")
plt.tight_layout()
plt.savefig("location_sales.png")
plt.show()
plt.close()

print("\nGenerating Status Distribution...")
status_counts = (
    df["status"]
    .value_counts()
)
plt.figure(figsize=(8,5))
status_counts.plot(kind="bar")
plt.title("Order Status Distribution")
plt.tight_layout()
plt.savefig("status_distribution.png")
plt.show()
plt.close()

print("\nGenerating Correlation Heatmap...")
'''numeric_df = df[
    [
        "price",
        "quantity",
        "total_sales",
        "year"
    ]
]'''
available_cols = [
    col for col in
    ["price", "quantity", "total_sales", "year"]
    if col in df.columns
]

numeric_df = df[available_cols]
corr = numeric_df.corr()
plt.figure(figsize=(8,6))
plt.imshow(corr)
plt.colorbar()
plt.xticks(
    range(len(corr.columns)),
    corr.columns,
    rotation=90
)
plt.yticks(
    range(len(corr.columns)),
    corr.columns
)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("correlation_heatmap.png")
plt.show()
plt.close()

conn.close()
print("\nTask 2 completed successfully")
print("\nDtabase Created: amazon_sales.db")
print("\nCharts saved successfully")