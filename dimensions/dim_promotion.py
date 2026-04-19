import pandas as pd

promotions = pd.read_csv("data/promotions.csv")

promotions = promotions.drop_duplicates()
promotions["discount"] = promotions["discount"].fillna(0)
promotions = promotions.reset_index(drop=True)
promotions["PromotionKey"] = promotions.index + 1

dim_promotion = promotions[[
    "PromotionKey",
    "promotion_id",
    "discount"
]]

dim_promotion.to_csv("data/dim_promotion.csv", index=False)

print("✅ dim_promotion créée")