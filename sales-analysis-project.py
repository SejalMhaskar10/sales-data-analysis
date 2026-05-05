"""
Sales Data Analysis Project
Complete working solution for sales data analysis
"""

# Import required libraries
import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# ============================================
# STEP 1: LOAD THE DATA
# ============================================

print("\n" + "="*70)
print(" SALES DATA ANALYSIS SYSTEM ")
print("="*70)

# Load the CSV file
try:
    df = pd.read_csv('sales_data.csv')
    print("\n✓ SUCCESS: Data loaded successfully!")
except FileNotFoundError:
    print("\n✗ ERROR: sales_data.csv not found in current directory!")
    print("  Please ensure the file exists and try again.")
    exit()

# ============================================
# STEP 2: EXPLORE THE DATA
# ============================================

print("\n" + "="*70)
print(" DATA EXPLORATION ")
print("="*70)

print(f"\nDataset Information:")
print(f"  • Number of rows: {df.shape[0]}")
print(f"  • Number of columns: {df.shape[1]}")
print(f"  • Column names: {', '.join(df.columns)}")

print("\nFirst 5 rows of data:")
print(df.head().to_string())

print("\nData Types:")
for col in df.columns:
    print(f"  • {col}: {df[col].dtype}")

print("\nBasic Statistics:")
print(df.describe().round(2))

# ============================================
# STEP 3: CLEAN THE DATA
# ============================================

print("\n" + "="*70)
print(" DATA CLEANING ")
print("="*70)

# Check for missing values
print("\nChecking for missing values:")
missing = df.isnull().sum()
if missing.sum() == 0:
    print("  ✓ No missing values found!")
else:
    print(f"  ✗ Found {missing.sum()} missing values")
    print(missing[missing > 0])

# Check for duplicates
print("\nChecking for duplicate rows:")
duplicates = df.duplicated().sum()
if duplicates == 0:
    print("  ✓ No duplicate rows found!")
else:
    print(f"  ✗ Found {duplicates} duplicates - removing...")
    df = df.drop_duplicates()

# Convert Date to datetime
df['Date'] = pd.to_datetime(df['Date'])
print("\n✓ Date column converted to datetime format")

# Validate Total_Sales calculation
df['Calculated_Total'] = df['Quantity'] * df['Price']
mismatch = (df['Total_Sales'] != df['Calculated_Total']).sum()
if mismatch == 0:
    print("  ✓ Total_Sales column is correctly calculated!")
else:
    print(f"  ⚠ Warning: {mismatch} rows have mismatched totals")

# Remove temporary column
df = df.drop('Calculated_Total', axis=1)

# ============================================
# STEP 4: ANALYZE SALES DATA
# ============================================

print("\n" + "="*70)
print(" SALES ANALYSIS METRICS ")
print("="*70)

# METRIC 1: Total Revenue
total_revenue = df['Total_Sales'].sum()
print(f"\n📊 METRIC 1: TOTAL REVENUE")
print(f"   ${total_revenue:,.2f}")

# METRIC 2: Best Selling Product (by revenue)
product_revenue = df.groupby('Product')['Total_Sales'].sum().sort_values(ascending=False)
best_product = product_revenue.index[0]
best_product_revenue = product_revenue.iloc[0]

print(f"\n🏆 METRIC 2: BEST SELLING PRODUCT")
print(f"   Product: {best_product}")
print(f"   Total Revenue: ${best_product_revenue:,.2f}")

print("\n   All Products Performance:")
for product, revenue in product_revenue.items():
    percentage = (revenue / total_revenue) * 100
    print(f"   • {product:12} : ${revenue:>12,.2f} ({percentage:>5.1f}%)")

# METRIC 3: Total Units Sold
total_units = df['Quantity'].sum()
print(f"\n📦 METRIC 3: TOTAL UNITS SOLD")
print(f"   {total_units:,} units")

# METRIC 4: Average Order Value
avg_order = df['Total_Sales'].mean()
print(f"\n💰 METRIC 4: AVERAGE ORDER VALUE")
print(f"   ${avg_order:,.2f} per transaction")

# METRIC 5: Sales by Region
region_revenue = df.groupby('Region')['Total_Sales'].sum().sort_values(ascending=False)
print(f"\n🌍 METRIC 5: SALES BY REGION")
for region, revenue in region_revenue.items():
    percentage = (revenue / total_revenue) * 100
    bar = "█" * int(percentage / 2)
    print(f"   • {region:8} : ${revenue:>12,.2f} ({percentage:>5.1f}%) {bar}")

# METRIC 6: Monthly Sales
df['Month'] = df['Date'].dt.month_name()
monthly_revenue = df.groupby('Month')['Total_Sales'].sum()
print(f"\n📅 METRIC 6: MONTHLY SALES TREND")
for month in ['January', 'February', 'March', 'April']:
    if month in monthly_revenue.index:
        revenue = monthly_revenue[month]
        percentage = (revenue / total_revenue) * 100
        print(f"   • {month:9} : ${revenue:>12,.2f} ({percentage:>5.1f}%)")

# ============================================
# STEP 5: ADVANCED ANALYSIS
# ============================================

print("\n" + "="*70)
print(" ADVANCED INSIGHTS ")
print("="*70)

# Top 5 transactions
top_5 = df.nlargest(5, 'Total_Sales')[['Date', 'Product', 'Quantity', 'Total_Sales']]
print("\n🏅 TOP 5 HIGHEST VALUE TRANSACTIONS:")
print(top_5.to_string(index=False))

# Bottom 5 transactions
bottom_5 = df.nsmallest(5, 'Total_Sales')[['Date', 'Product', 'Quantity', 'Total_Sales']]
print("\n📉 BOTTOM 5 LOWEST VALUE TRANSACTIONS:")
print(bottom_5.to_string(index=False))

# Product popularity by quantity
product_qty = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
print("\n📈 PRODUCT POPULARITY (by units sold):")
for product, qty in product_qty.items():
    print(f"   • {product:12} : {qty:>4} units")

# Customer insights
unique_customers = df['Customer_ID'].nunique()
print(f"\n👥 CUSTOMER INSIGHTS:")
print(f"   • Unique Customers: {unique_customers}")
print(f"   • Total Transactions: {len(df)}")
print(f"   • Avg Transactions per Customer: {len(df)/unique_customers:.1f}")
print(f"   • Revenue per Customer: ${total_revenue/unique_customers:,.2f}")

# Best selling day of week
df['DayOfWeek'] = df['Date'].dt.day_name()
day_revenue = df.groupby('DayOfWeek')['Total_Sales'].sum().sort_values(ascending=False)
print(f"\n📆 BEST PERFORMING DAYS:")
for day, revenue in day_revenue.head(3).items():
    print(f"   • {day:10} : ${revenue:>12,.2f}")

# Price analysis by product
price_stats = df.groupby('Product')['Price'].agg(['mean', 'min', 'max']).round(2)
print(f"\n💰 PRICE ANALYSIS BY PRODUCT:")
print(price_stats.to_string())

# ============================================
# STEP 6: EXPORT RESULTS
# ============================================

print("\n" + "="*70)
print(" EXPORTING RESULTS ")
print("="*70)

# Export summary to CSV
summary_data = {
    'Metric': [
        'Total Revenue',
        'Total Units Sold',
        'Average Order Value',
        'Best Selling Product',
        'Best Product Revenue',
        'Number of Transactions',
        'Unique Customers',
        'Revenue per Customer'
    ],
    'Value': [
        f'${total_revenue:,.2f}',
        f'{total_units:,}',
        f'${avg_order:,.2f}',
        best_product,
        f'${best_product_revenue:,.2f}',
        f'{len(df)}',
        f'{unique_customers}',
        f'${total_revenue/unique_customers:,.2f}'
    ]
}

summary_df = pd.DataFrame(summary_data)
summary_df.to_csv('analysis_summary.csv', index=False)
print("✓ Created: analysis_summary.csv")

# Export product performance
product_summary = df.groupby('Product').agg({
    'Total_Sales': 'sum',
    'Quantity': 'sum',
    'Price': 'mean'
}).round(2)
product_summary.columns = ['Total Revenue', 'Units Sold', 'Average Price']
product_summary = product_summary.sort_values('Total Revenue', ascending=False)
product_summary.to_csv('product_performance.csv')
print("✓ Created: product_performance.csv")

# Export regional performance
region_summary = df.groupby('Region').agg({
    'Total_Sales': 'sum',
    'Quantity': 'sum',
    'Customer_ID': 'nunique'
}).round(2)
region_summary.columns = ['Total Revenue', 'Units Sold', 'Unique Customers']
region_summary = region_summary.sort_values('Total Revenue', ascending=False)
region_summary.to_csv('regional_performance.csv')
print("✓ Created: regional_performance.csv")

# ============================================
# STEP 7: EXECUTIVE SUMMARY REPORT
# ============================================

print("\n" + "="*70)
print(" EXECUTIVE SUMMARY ")
print("="*70)

# Calculate key percentages
best_product_pct = (best_product_revenue / total_revenue) * 100
top_region = region_revenue.index[0]
top_region_pct = (region_revenue.iloc[0] / total_revenue) * 100

summary_report = f"""
╔══════════════════════════════════════════════════════════════════════╗
║                     SALES PERFORMANCE DASHBOARD                       ║
║                        {datetime.now().strftime('%B %d, %Y')}                         ║
╠══════════════════════════════════════════════════════════════════════╣
║                                                                       ║
║  📊 OVERALL PERFORMANCE                                               ║
║  ─────────────────────────────────────────────────────────────────   ║
║     Total Revenue:      ${total_revenue:>28,.2f}                   ║
║     Total Units Sold:   {total_units:>28,} units                  ║
║     Transactions:        {len(df):>28,}                            ║
║     Unique Customers:    {unique_customers:>28,}                    ║
║                                                                       ║
║  🏆 TOP PERFORMERS                                                    ║
║  ─────────────────────────────────────────────────────────────────   ║
║     Best Product:        {best_product:>28}                         ║
║     Product Revenue:     ${best_product_revenue:>28,.2f}           ║
║     Product Share:       {best_product_pct:>27.1f}%                 ║
║                                                                       ║
║     Best Region:         {top_region:>28}                           ║
║     Region Revenue:      ${region_revenue.iloc[0]:>28,.2f}         ║
║     Region Share:        {top_region_pct:>27.1f}%                   ║
║                                                                       ║
║  💡 KEY INSIGHTS                                                     ║
║  ─────────────────────────────────────────────────────────────────   ║
║     • Average transaction value is ${avg_order:>26,.2f}                ║
║     • Each customer generates ${total_revenue/unique_customers:>16,.2f} on average    ║
║     • {product_qty.index[0]} is the most popular with {product_qty.iloc[0]} units sold        ║
║                                                                       ║
║  🎯 RECOMMENDATIONS                                                   ║
║  ─────────────────────────────────────────────────────────────────   ║
║     1. Focus marketing on {best_product} (accounts for {best_product_pct:.1f}% of sales)      ║
║     2. Increase inventory for top products before peak days          ║
║     3. Implement loyalty program to increase customer retention      ║
║     4. Consider promotions in underperforming regions                ║
║                                                                       ║
╚══════════════════════════════════════════════════════════════════════╝
"""

print(summary_report)

# ============================================
# STEP 8: VERIFICATION
# ============================================

print("\n" + "="*70)
print(" ANALYSIS COMPLETED SUCCESSFULLY ")
print("="*70)

print("\nFiles generated in current directory:")
print("  • analysis_summary.csv     - Key metrics table")
print("  • product_performance.csv  - Product-level analysis")
print("  • regional_performance.csv - Region-level analysis")

print("\n✓ All tasks completed!")
print("  ✓ Data loaded and cleaned")
print("  ✓ 6+ metrics calculated")
print("  ✓ Reports generated")
print("  ✓ CSV exports created")