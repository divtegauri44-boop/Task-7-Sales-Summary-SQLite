import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("Superstore.csv", encoding='latin1')

print("Dataset Loaded Successfully")

# Create SQLite Database
conn = sqlite3.connect("sales_data.db")

# Store dataset into SQLite
df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False
)

print("Database Created Successfully")

# SQL Query
query = """
SELECT
    Category,
    SUM(Quantity) AS Total_Quantity,
    ROUND(SUM(Sales),2) AS Revenue
FROM sales
GROUP BY Category
ORDER BY Revenue DESC
"""

# Execute Query
result = pd.read_sql_query(query, conn)

print("\nSales Summary:\n")
print(result)

# Create Bar Chart
plt.figure(figsize=(8,5))

plt.bar(
    result["Category"],
    result["Revenue"]
)

plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.tight_layout()

plt.savefig("sales_chart.png")

plt.show()

conn.close()