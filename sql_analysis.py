import pandas as pd
import sqlite3
#load data
df=pd.read_csv("data/cleaned_sales_data.csv")
#connect sql database
conn=sqlite3.connect("sales.db")
#load data 
df.to_sql("sales",conn,if_exists="replace",index=False)
#top customer by sales
query1 = """
SELECT Customer_ID, SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Customer_ID
ORDER BY Total_Sales DESC
LIMIT 5
"""
print("Top customers by sales:")
print(pd.read_sql(query1,conn))
#category wise profit
query2 = """
SELECT Category, SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Category
"""
print("\nProfit by Category:")
print(pd.read_sql(query2, conn))
conn.close()
