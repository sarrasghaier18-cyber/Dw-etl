import pandas as pd

suppliers = pd.read_csv("data/suppliers.csv")

suppliers = suppliers.drop_duplicates()
suppliers = suppliers.fillna("Unknown")

suppliers = suppliers.reset_index(drop=True)
suppliers["SupplierKey"] = suppliers.index + 1

dim_supplier = suppliers[[
    "SupplierKey",
    "supplier_id",
    "country"
]]

dim_supplier.to_csv("data/dim_supplier.csv", index=False)

print("✅ dim_supplier créée")