import pandas as pd

# =========================
# 1. LOAD DATA
# =========================
orders = pd.read_csv("data/orders.csv")
order_items = pd.read_csv("data/order_items.csv")
payments = pd.read_csv("data/payments.csv")
returns = pd.read_csv("data/returns.csv")
promotions = pd.read_csv("data/promotions.csv")
dim_date = pd.read_csv("data/dim_date.csv")

print("✅ Données chargées")

# =========================
# 2. CONVERT DATES
# =========================
orders["order_date"] = pd.to_datetime(orders["order_date"])
dim_date["Date"] = pd.to_datetime(dim_date["Date"])

# =========================
# 3. TOTAL ORDER VALUE
# =========================
order_items["total_price"] = order_items["price"] * order_items["qty"]

fact = order_items.groupby("order_id").agg(
    total_order_value=("total_price", "sum"),
    total_quantity=("qty", "sum")
).reset_index()

# =========================
# 4. PAYMENTS
# =========================
payments_agg = payments.groupby("order_id")["amount"].sum().reset_index()
payments_agg.rename(columns={"amount": "total_payment"}, inplace=True)

fact = fact.merge(payments_agg, on="order_id", how="left")

# =========================
# 5. PROMOTIONS
# =========================
fact = fact.merge(orders[["order_id", "promotion_id"]], on="order_id", how="left")
fact = fact.merge(promotions, on="promotion_id", how="left")

fact["discount"] = fact["discount"].fillna(0)

fact["total_discount"] = fact["total_order_value"] * fact["discount"] / 100

# =========================
# 6. RETURNS
# =========================
returns_merged = returns.merge(
    order_items[["order_item_id", "order_id"]],
    on="order_item_id",
    how="left"
)

returns_total = returns_merged.groupby("order_id")["refund"].sum().reset_index()

fact = fact.merge(returns_total, on="order_id", how="left")
fact["refund"] = fact["refund"].fillna(0)

# =========================
# 7. KPI FINAL
# =========================
fact["net_sales"] = fact["total_order_value"] - fact["total_discount"] - fact["refund"]

fact["payment_diff"] = fact["total_payment"] - fact["net_sales"]

fact["is_returned"] = fact["refund"].apply(lambda x: 1 if x > 0 else 0)

# ✅ KPI DATA QUALITY
fact["is_valid_order"] = fact["payment_diff"].apply(lambda x: 1 if abs(x) < 1 else 0)

def classify_diff(x):
    if abs(x) < 1:
        return "OK"
    elif x > 0:
        return "Overpaid"
    else:
        return "Underpaid"

fact["payment_status"] = fact["payment_diff"].apply(classify_diff)

# =========================
# 8. ADD DIMENSIONS (orders)
# =========================
fact = fact.merge(
    orders[["order_id", "customer_id", "store_id", "order_date"]],
    on="order_id",
    how="left"
)

# =========================
# 9. JOIN AVEC DIM_DATE
# =========================
fact = fact.merge(
    dim_date[["Date", "DateKey"]],
    left_on="order_date",
    right_on="Date",
    how="left"
)

fact.rename(columns={"DateKey": "date_key"}, inplace=True)

# =========================
# 10. CLEAN FINAL ✅ (CORRIGÉ ICI)
# =========================
fact = fact[[
    "order_id",
    "date_key",
    "customer_id",
    "store_id",
    "promotion_id",
    "total_order_value",
    "total_discount",
    "refund",
    "total_payment",
    "net_sales",
    "total_quantity",
    "payment_diff",
    "is_valid_order",     
    "payment_status",     
    "is_returned"
]]

# =========================
# 11. EXPORT
# =========================
fact.to_csv("data/fact_sales.csv", index=False)

print("✅ FACT TABLE finale créée avec succès")
print(fact.head())