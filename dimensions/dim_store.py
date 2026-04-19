import pandas as pd

stores = pd.read_csv("data/stores.csv")

stores = stores.drop_duplicates()
stores = stores.fillna("Unknown")

stores = stores.reset_index(drop=True)
stores["StoreKey"] = stores.index + 1

dim_store = stores[[
    "StoreKey",
    "store_id",
    "city"
]]

dim_store.to_csv("data/dim_store.csv", index=False)

print("✅ dim_store créée")