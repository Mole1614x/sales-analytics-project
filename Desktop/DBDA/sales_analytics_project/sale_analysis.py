import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Load Dataset 

df = pd.read_csv("data/sales.csv", encoding="latin1")

print(f"Original Data: {df.head()}")

print(f"Dataset Shape: {df.shape}")

print(f"Columns in Dataset: {df.columns}")

# Clean Data

df.drop_duplicates(inplace=True) # Remove duplicates

df.dropna(subset=["Order Date", "Category", "Region", "Product Name", "Sales", "Quantity", "Profit"], inplace=True) # Drop rows with missing values

# Remove rows where date conversion failed

df['Order Date'] = pd.to_datetime(df["Order Date"],errors="coerce")
df["Ship Date"] = pd.to_datetime(df["Ship Date"],errors="coerce")     # Coerce: NaT(Not a Time, Similar to NaN)

# Remove rows where date conversion did not work

df.dropna(subset=["Order Date"], inplace=True)

# Convert numeric columns safely
# will change anydatatype value to numeric if string will turn to NaN or empty String to Nan

df['Sales'] = pd.to_numeric(df['Sales'], errors="coerce") # Converts to NaN
df['Quantity'] = pd.to_numeric(df["Quantity"],errors="coerce")
df['Discount'] = pd.to_numeric(df['Discount'],errors="coerce")
df['Profit'] = pd.to_numeric(df['Profit'],errors="coerce")      # errors="raise" will raise an error and stop the program

# Remove rows where important numeric values are missing

df.dropna(subset=['Sales','Quantity','Profit'],inplace=True)

# Create new useful columns

df['Year'] = df['Order Date'].dt.year           # will convert date to Year
df['Month'] = df['Order Date'].dt.month         # will convert date to month
df['Month_Name'] = df['Order Date'].dt.month    # will convert date to month name

print(f"Cleaned Data: {df.head()}")
print(f"Cleaned Dataset Shape: {df.shape}")


#--------------------------------------------
# 3. Connect to Sqlite database
#--------------------------------------------

conn = sqlite3.connect("sales.db",isolation_level=None)

# store cleaned data into SQLite table

# Connect to SQLite database and save the cleaned DataFrame into a table named "sales".
# If the table already exists, replace it with the latest cleaned data.

df.to_sql("sales", conn, if_exists="replace", index=False)
print("Data inserted into SQLite database successfully.")

#---------------------------------------------
# 4. SQL Queries for Analysis
#---------------------------------------------

# Category-wise revenue

category_sales = pd.read_sql_query("""
SELECT Category,Round(SUM(Sales),2) As Revenue From sales GROUP BY Category ORDER BY Revenue DESC;""", conn)

# Adds all sales values for each category and rounds the result to 2 decimal places. The final column name becomes Revenue.
# Without conn, pandas will not know which database to read from.

# Region_wise revenue

region_sales = pd.read_sql_query("""SELECT Region,ROUND(SUM(Sales),2) As Revenue From sales Group By Region Order By Revenue DESC;""", conn)

# Segment_wise sales

segment_sales = pd.read_sql_query("""Select Segment, Round(SUM(Sales),2) As Revenue From sales Group By Segment Order By Revenue Desc;""",conn)

# Top 10 products by revenue

top_products = pd.read_sql_query("""Select "Product Name", Round(Sum(Sales),2) As Revenue From Sales Group By "Product Name" Order By Revenue DESC LIMIT 10;""", conn)

# Category-wise profit

category_profit = pd.read_sql_query("""Select category, Round(Sum(Profit),2) As Total_Profit From sales Group By Category Order By Total_Profit DESC;""",conn)

# Region-wise profit
region_profit = pd.read_sql_query("""
SELECT 
    Region, 
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM sales
GROUP BY Region
ORDER BY Total_Profit DESC;
""", conn)

# Monthly Sales

monthly_sales = pd.read_sql_query("""Select Year,Month,Round(Sum(Sales),2) As Revenue From sales Group By Year, Month Order By Year, Month;""", conn)

# Top 10 states by revenue

state_sales = pd.read_sql_query("""Select state,Round(Sum(sales),2) As Revenue From sales Group By State Order By Revenue DESC LIMIT 10;""", conn)

# Top 10 sub-category by revenue

sub_category_sales = pd.read_sql_query("""select "Sub-Category",Round(Sum(Sales),2) As Revenue From sales Group By "Sub-Category" Order By Revenue DESC Limit 10;""",conn)

#-------------------------------------------
# 5. Display Analytics Results
#-------------------------------------------

print(f"Category-wise Revenue: {category_sales}")
print(f"Region-wise Revenue: {region_sales}")
print(f"Segment-wise Revenue: {segment_sales}")
print(f"Top 10 Products by Revenue: {top_products}")
print(f"Category-wise Profit: {category_profit}")
print(f"Region-wise Profit: {region_profit}")
print(f"Monthly Sales: {monthly_sales.head()}")
print(f"Top 10 States by Revenue: {state_sales}")
print(f"Top 10 Sub-Categories by Revenue: {sub_category_sales}")

# --------------------------------------------------
# 6. Save Reports as CSV files
# --------------------------------------------------


category_sales.to_csv("category_sales_report.csv", index=False)
region_sales.to_csv("region_sales_report.csv", index=False)
segment_sales.to_csv("segment_sales_report.csv", index=False)
top_products.to_csv("top_products_report.csv", index=False)
category_profit.to_csv("category_profit_report.csv", index=False)
region_profit.to_csv("region_profit_report.csv", index=False)
monthly_sales.to_csv("monthly_sales_report.csv", index=False)
state_sales.to_csv("state_sales_report.csv", index=False)
sub_category_sales.to_csv("sub_category_sales_report.csv", index=False)

print("\nAll reports generated successfully.")


# --------------------------------------------------
# 7. Create Charts
# --------------------------------------------------

# Chart 1: Category-wise Revenue

category_sales.plot(kind="bar", x="Category", y="Revenue", legend=False)
plt.title("Category-wise Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()              # Adjust spacing so that labels do not overlab
plt.show()

# Chart2: Region-wise Revenue

region_sales.plot(kind="bar", x="Region", y="Revenue", legend=False)
plt.title("Region-wise Revenue")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# Char3: Segment_wise Revenue

segment_sales.plot(kind="bar", x="Segment", y="Revenue", legend=False)
plt.title("Segment-wise Revenue")
plt.xlabel("Segment")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()

# Chart4: Category-wise Profit

category_profit.plot(kind="bar", x="Category", y="Total_Profit", legend=False)
plt.title("Category-wise Profit")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()

# Chart5: Region-wise Profit

region_profit.plot(kind="bar", x="Region", y="Total_Profit", legend=False)
plt.title("Region-wise Profit")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()

# Chart6: Top 10 States by revenue
state_sales.plot(kind="bar", x="State", y="Revenue", legend=False)
plt.title("Top 10 States by Revenue")
plt.xlabel("State")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Chart7: Top 10 Sub-Categories by Revenue
sub_category_sales.plot(kind="bar", x="Sub-Category", y="Revenue", legend=False)
plt.title("Top 10 Sub-Categories by Revenue")
plt.xlabel("Sub-Category")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Chart8 : Monthly Sales Trend

# Chart 8: Monthly Sales Trend
monthly_sales["Year_Month"] = monthly_sales["Year"].astype(str) + "-" + monthly_sales["Month"].astype(str)             
 # Converts the Year column into text.
#monthly_sales["Month"].astype(str)


monthly_sales.plot(kind="line", x="Year_Month", y="Revenue", marker="o", legend=False)
plt.title("Monthly Sales Trend")
plt.xlabel("Year-Month")
plt.ylabel("Revenue")
plt.xticks(rotation=90)                 # This rotates the X-axis labels by 90 degrees.
plt.tight_layout()
plt.show()


"""X-axis = Year_Month
Y-axis = Revenue
marker="o" = shows circles on each point"""


# --------------------------------------------------
# 8. Close database connection
# --------------------------------------------------

conn.close()

print("\nProject executed successfully.")