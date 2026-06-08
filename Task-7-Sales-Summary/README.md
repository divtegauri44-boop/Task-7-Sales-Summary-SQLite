# Task 7 - Sales Summary using SQLite and Python

## Objective

Analyze sales data using SQL queries inside Python and create a simple visualization.

## Tools Used

- Python
- SQLite3
- Pandas
- Matplotlib

## Dataset

Superstore Dataset

## Process

1. Loaded CSV dataset using Pandas.
2. Created SQLite database.
3. Imported dataset into SQLite table.
4. Executed SQL query.
5. Generated sales summary.
6. Created revenue bar chart.

## SQL Query

```sql
SELECT
Category,
SUM(Quantity) AS Total_Quantity,
SUM(Sales) AS Revenue
FROM sales
GROUP BY Category;
```

## Output

- Total Quantity Sold by Category
- Total Revenue by Category
- Revenue Bar Chart

## Learning Outcome

- SQL with Python
- SQLite Database
- Pandas Data Analysis
- Matplotlib Visualization