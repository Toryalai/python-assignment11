import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Database path (relative to assignment11 folder)
DB_PATH = "./db/lesson.db"

# SQL query to join tables and calculate revenue per employee
SQL_QUERY = """
SELECT 
    last_name, 
    SUM(price * quantity) AS revenue 
FROM employees e 
JOIN orders o ON e.employee_id = o.employee_id 
JOIN line_items l ON o.order_id = l.order_id 
JOIN products p ON l.product_id = p.product_id 
GROUP BY e.employee_id
"""

# Connect to the database
print(f"Connecting to database: {DB_PATH}")
conn = sqlite3.connect(DB_PATH)

# Load data into a DataFrame
print("Loading employee revenue data...")
employee_results = pd.read_sql_query(SQL_QUERY, conn)

# Close the database connection
conn.close()
print(f"Data loaded successfully! Found {len(employee_results)} employees.\n")

# Display the data
print("Employee Revenue Data:")
print(employee_results)
print(f"\nTotal Revenue: ${employee_results['revenue'].sum():,.2f}")


# Set the index to last_name 
employee_results = employee_results.set_index('last_name')

# Create the bar chart using Pandas plotting
print("\nGenerating bar chart...")

# Create figure with specified size
plt.figure(figsize=(10, 6))

# Plot the bar chart
ax = employee_results['revenue'].plot(
    kind='bar',
    color='steelblue',          
    edgecolor='black',          
    linewidth=1.2,              
    alpha=0.8                   
)

# Add title
plt.title(
    'Employee Revenue Performance',
    fontsize=16,
    fontweight='bold',
    pad=20
)

# Add axis labels
plt.xlabel(
    'Employee Last Name',
    fontsize=12,
    fontweight='bold'
)

plt.ylabel(
    'Total Revenue ($)',
    fontsize=12,
    fontweight='bold'
)

# Format y-axis to show dollar amounts
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))

# Rotate x-axis labels for better readability
plt.xticks(rotation=45, ha='right')

# Add grid for better readability (only on y-axis)
plt.grid(axis='y', alpha=0.3, linestyle='--')

# Add value labels on top of each bar
for container in ax.containers:
    ax.bar_label(container, fmt='$%.0f', padding=3)


plt.tight_layout()
print("Displaying chart...")
plt.show()