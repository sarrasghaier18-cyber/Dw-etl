import pandas as pd

# Charger données
products = pd.read_csv("data/products.csv")

# Nettoyage
products = products.drop_duplicates()
products = products.fillna("Unknown")

# Surrogate key
products = products.reset_index(drop=True)
products["ProductKey"] = products.index + 1

# Sélection colonnes
dim_product = products[[
    "ProductKey",
    "product_id",
    "category_id",
    "supplier_id",
    "price"
]]

# Sauvegarde
dim_product.to_csv("data/dim_product.csv", index=False)

print("✅ dim_product créée")