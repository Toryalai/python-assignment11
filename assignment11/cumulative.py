import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Database path
DB_PATH = "./db/lesson.db"

# SQL query to get total price per order
SQL_QUERY = """
SELECT 
    o.order_id,
    SUM(p.price * l.quantity) AS total_price
FROM orders o
JOIN line_items l ON o.order_id = l.order_id
JOIN products p ON l.product_id = p.product_id
GROUP BY o.order_id
ORDER BY o.order_id
"""

# Connect to database
print(f"Connecting to database: {DB_PATH}")
conn = sqlite3.connect(DB_PATH)

# Load data into DataFrame
print("Loading order data...")
df = pd.read_sql_query(SQL_QUERY, conn)
conn.close()

print(f"Loaded {len(df)} orders\n")

# Display sample of data
print("Sample Order Data:")
print(df.head(10))
print(f"\nTotal Revenue: ${df['total_price'].sum():,.2f}\n")

print("Calculating cumulative revenue...")

# Method 1: Using apply() with custom function
def cumulative(row):
    totals_above = df['total_price'][0:row.name+1]
    return totals_above.sum()


#df['cumulative'] = df.apply(cumulative, axis=1)

# Method 2: Using cumsum() 
df['cumulative'] = df['total_price'].cumsum()

print("Cumulative revenue calculated\n")

# Display cumulative data sample
print("Order Data with Cumulative Revenue:")
print(df.head(10))
print(f"\nFinal Cumulative Revenue: ${df['cumulative'].iloc[-1]:,.2f}\n")

print("Creating line plot...")

# Create figure with custom size
plt.figure(figsize=(12, 7))

# Create line plot using Pandas plotting
ax = df.plot(
    x='order_id',
    y='cumulative',
    kind='line',
    color='darkgreen',
    linewidth=2.5,
    figsize=(12, 7),
    legend=False
)

# Title
plt.title(
    'Cumulative Revenue Over Time',
    fontsize=18,
    fontweight='bold',
    pad=20,
    color='#2c3e50'
)

# Axis labels
plt.xlabel(
    'Order ID',
    fontsize=13,
    fontweight='bold',
    color='#34495e'
)

plt.ylabel(
    'Cumulative Revenue ($)',
    fontsize=13,
    fontweight='bold',
    color='#34495e'
)

# Format y-axis with dollar signs and commas
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))

# Add grid for better readability
plt.grid(True, alpha=0.3, linestyle='--', linewidth=0.8)
ax.set_axisbelow(True)

# Add shading under the line
plt.fill_between(
    df['order_id'],
    df['cumulative'],
    alpha=0.2,
    color='darkgreen'
)

# Adjust layout
plt.tight_layout()
plt.show()