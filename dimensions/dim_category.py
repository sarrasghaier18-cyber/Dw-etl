import pandas as pd

categories = pd.read_csv("data/categories.csv")

categories = categories.drop_duplicates()
categories = categories.fillna("Unknown")

categories = categories.reset_index(drop=True)
categories["CategoryKey"] = categories.index + 1

dim_category = categories[[
    "CategoryKey",
    "category_id",
    "category_name"
]]

dim_category.to_csv("data/dim_category.csv", index=False)

print("✅ dim_category créée")