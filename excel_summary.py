import pandas as pd
df = pd.read_csv("data/cleaned_sales_data.csv")
# Pivot table: Category summary
category_summary = df.pivot_table(
    values=["Sales", "Profit"],
    index="Category",
    aggfunc="sum"
)
# Pivot Monthly sales
monthly_summary = df.pivot_table(
    values="Sales",
    index="Month",
    aggfunc="sum"
)
# Save to Excel
with pd.ExcelWriter("outputs/sales_summary.xlsx") as writer:
    category_summary.to_excel(writer, sheet_name="Category Summary")
    monthly_summary.to_excel(writer, sheet_name="Monthly Summary")
print("✅ Excel file created for pivot tables")
