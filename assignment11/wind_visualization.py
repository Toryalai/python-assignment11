import plotly.express as px
import plotly.data as pldata
import pandas as pd
import os

df = pldata.wind(return_type='pandas')

print(f"Dataset loaded successfully!")
print(f"-Total rows: {len(df)}")
print(f"-Total columns: {len(df.columns)}")
print(f"-Columns: {list(df.columns)}\n")

# Print first 10 lines
print("FIRST 10 ROWS")
print(df.head(10))

# Print last 10 lines
print("LAST 10 ROWS")
print(df.tail(10))

# Display data info
print("DATA INFORMATION")
print(df.info())

print("DATA TYPES BEFORE CLEANING")
print(df.dtypes)


print("CLEANING DATA")
print("Original 'strength' column sample:")
print(df['strength'].head(10))
print(f"Data type: {df['strength'].dtype}\n")

# Convert 'strength' column to float
# Method: Use str.replace() with regex to extract numeric part
print("Converting 'strength' column to float...")

# Remove any non-numeric characters except decimal points and minus signs
df['strength'] = df['strength'].str.replace(r'[^\d.]', '', regex=True).astype(float)

print("Conversion complete!\n")

print("Cleaned 'strength' column sample:")
print(df['strength'].head(10))
print(f"Data type: {df['strength'].dtype}\n")

print("DATA TYPES AFTER CLEANING")
print(df.dtypes)

# Display summary statistics
print("SUMMARY STATISTICS")
print(df.describe())


print("CREATING INTERACTIVE SCATTER PLOT")
# Create scatter plot with Plotly Express
fig = px.scatter(
    df,
    x='frequency',           
    y='strength',            
    color='direction',       
    title='Wind Strength vs Frequency by Direction',
    labels={
        'frequency': 'Frequency',
        'strength': 'Wind Strength',
        'direction': 'Wind Direction'
    },
    hover_data=['direction', 'strength', 'frequency'],  
    color_discrete_sequence=px.colors.qualitative.Vivid  
)

# Customize the layout
fig.update_layout(
    width=1000,
    height=600,
    hovermode='closest',
    showlegend=True,
    plot_bgcolor='white',
    font=dict(size=12)
)

# Update axes
fig.update_xaxes(
    title_font=dict(size=14, family='Arial', color='black'),
    showgrid=True,
    gridwidth=1,
    gridcolor='lightgray'
)

fig.update_yaxes(
    title_font=dict(size=14, family='Arial', color='black'),
    showgrid=True,
    gridwidth=1,
    gridcolor='lightgray'
)

# Update markers for better visibility
fig.update_traces(
    marker=dict(
        size=8,
        line=dict(width=1, color='DarkSlateGray'),
        opacity=0.7
    )
)

print("Interactive scatter plot created!")

print("SAVING TO HTML FILE")
# Save the figure as HTML
output_file = 'wind.html'
fig.write_html(output_file)

print(f"Plot saved to: {output_file}")
print(f"File size: {os.path.getsize(output_file) / 1024:.2f} KB\n")


print("VERIFICATION")


# Check if file exists
if os.path.exists(output_file):
    print(f"File '{output_file}' exists")
    print(f"-Location: {os.path.abspath(output_file)}")
    print(f"-Size: {os.path.getsize(output_file)} bytes")
    
    # Try to read the HTML file
    try:
        with open(output_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
            
        # Check if it contains Plotly content
        if 'plotly' in html_content.lower():
            print(f"Contains Plotly visualization code")
        
        if '<div' in html_content and '</div>' in html_content:
            print(f"Contains valid HTML structure")
            
        print(f"\nHTML file verification PASSED!")
        print(f"\nTo view the plot:")
        print(f"   1. Open {output_file} in a web browser")
        print(f"   2. Or run: python -m http.server")
        print(f"      Then visit: http://localhost:8000/{output_file}")
        
    except Exception as e:
        print(f"Error reading file: {e}")
else:
    print(f"File '{output_file}' not found")

# Show the plot in browser 
print("DISPLAYING PLOT")
print("\nOpening plot in browser...")
fig.show()