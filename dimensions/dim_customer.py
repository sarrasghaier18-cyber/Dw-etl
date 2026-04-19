import pandas as pd

# ---------------------------
# 1. Charger les données
# ---------------------------
customers = pd.read_csv("data/customers.csv")

# ---------------------------
# 2. Nettoyage
# ---------------------------
customers = customers.drop_duplicates()

# Vérifier clé primaire
customers = customers.dropna(subset=["customer_id"])

# ---------------------------
# 3. Création de la dimension
# ---------------------------
dim_customer = customers[['customer_id', 'city', 'signup_date']].copy()

# ---------------------------
# 4. Enrichissement (niveau master)
# ---------------------------
dim_customer['year_signup'] = pd.to_datetime(dim_customer['signup_date']).dt.year
dim_customer['month_signup'] = pd.to_datetime(dim_customer['signup_date']).dt.month

# ---------------------------
# 5. Surrogate Key
# ---------------------------
dim_customer = dim_customer.reset_index(drop=True)
dim_customer['customer_key'] = dim_customer.index + 1

# Mettre la clé en premier
cols = ['customer_key'] + [col for col in dim_customer.columns if col != 'customer_key']
dim_customer = dim_customer[cols]

# ---------------------------
# 6. Vérification
# ---------------------------
print(dim_customer.head())
print(dim_customer.info())

# ---------------------------
# 7. Sauvegarde
# ---------------------------
dim_customer.to_csv("data/dim_customer.csv", index=False)

print("✅ Dimension Customer créée avec succès")