import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
#create charts folder
os.makedirs("outputs/charts", exist_ok=True)
#load data
df=pd.read_csv("data/raw_sales_data.csv")
df.rename(columns={
    "ORDER_DATE": "Order_Date",
    "CATEGORY":"Category",
    "CUSTOMER_ID":"Customer_ID"
     },inplace=True)
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
#check missing values
print("Missing Values:\n", df.isnull().sum())
df["Month"] = df["Order_Date"].dt.month
df["Year"] = df["Order_Date"].dt.year
#save clean data
df.to_csv("data/cleaned_sales_data.csv", index=False)
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_customers = df["Customer_ID"].nunique()

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Total Customers:", total_customers)
#sales by category visualizations
plt.figure()
sns.barplot(data=df,x="Category",y="Sales",estimator=sum)
plt.title("Total Sales By Category")
plt.savefig("outputs/charts/sales_by_category.png")
plt.show()
 #Monthly Sales Trend
monthly_sales = df.groupby("Month")["Sales"].sum()
plt.figure()
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("outputs/charts/monthly_sales.png")
plt.show()
#Profit Distribution
plt.figure()
sns.histplot(df["Profit"], bins=30)
plt.title("Profit Distribution")
plt.savefig("outputs/charts/profit_distribution.png")
plt.show()



