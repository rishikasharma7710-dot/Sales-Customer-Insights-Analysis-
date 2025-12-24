import pandas as pd
import numpy as np
import os
os.makedirs("data",exist_ok=True)
np.random.seed(42)
#number of records
n=1000
#dataset
data={
    "ORDER_ID": range(1,n+1),
    "ORDER_DATE":pd.date_range(start="2024-01-01",periods=n,freq="D"),
    "CUSTOMER_ID": np.random.randint(1000,1100,n),
    "CATEGORY":np.random.choice(
        ["Electronics","Clothing","Home","Beauty"],n
    ),
    "Sales": np.random.randint(500,5000,n),
    "Cost": np.random.randint(300,3000,n),
    "Payment_mode":np.random.choice(["UPI","CARD","CASH"],n)
}
df=pd.DataFrame(data)
#profit
df["Profit"]=df["Sales"]-df["Cost"]
#save csv file
df.to_csv("data/raw_sales_data.csv", index=False)
print("Raw sales dataset created successfully")