import pandas as pd

orders = pd.read_csv("data/orders.csv")

dim_date = pd.DataFrame()
dim_date["Date"] = pd.date_range(start=orders["order_date"].min(),
                                  end=orders["order_date"].max())

dim_date["DateKey"] = dim_date.index + 1
dim_date["Year"] = dim_date["Date"].dt.year
dim_date["Month"] = dim_date["Date"].dt.month
dim_date["Day"] = dim_date["Date"].dt.day
dim_date["Quarter"] = dim_date["Date"].dt.quarter
dim_date["Weekday"] = dim_date["Date"].dt.day_name()

dim_date.to_csv("data/dim_date.csv", index=False)

print("✅ dim_date créée")