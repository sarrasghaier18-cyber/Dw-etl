# Importation des bibliothèques
import pandas as pd
import os

#lire les fichiers 
data_dir = "data"

customers = pd.read_csv(os.path.join(data_dir, "customers.csv"))

products = pd.read_csv(os.path.join(data_dir, "products.csv"))

employees = pd.read_csv(os.path.join(data_dir, "employees.csv"))

categories = pd.read_csv(os.path.join(data_dir, "categories.csv"))

order_items = pd.read_csv(os.path.join(data_dir, "order_items.csv"))

orders = pd.read_csv(os.path.join(data_dir, "orders.csv"))

payments = pd.read_csv(os.path.join(data_dir, "payments.csv"))

promotions = pd.read_csv(os.path.join(data_dir, "promotions.csv"))

returns = pd.read_csv(os.path.join(data_dir, "returns.csv"))

shipments = pd.read_csv(os.path.join(data_dir, "shipments.csv"))

stores = pd.read_csv(os.path.join(data_dir, "stores.csv"))

suppliers = pd.read_csv(os.path.join(data_dir, "suppliers.csv"))

#Vérifier l’importation et avoir un aperçu
print(customers.head())
print(customers.info())
print(products.head())
print(products.info())
print(employees.head())
print(employees.info())
print(categories.head())
print(categories.info())
print(order_items.head())
print(order_items.info())
print(orders.head())
print(orders.info())
print(payments.head())
print(payments.info())
print(promotions.head())
print(promotions.info())
print(returns.head())
print(returns.info())
print(shipments.head())
print(shipments.info())
print(stores.head())
print(stores.info())
print(suppliers.head())
print(suppliers.info())

#convertir de la date en datetime 
customers['signup_date'] = pd.to_datetime(customers['signup_date'])
orders['order_date'] = pd.to_datetime(orders['order_date'])

#Chngement de type int en type float pour les 'prix' , les amounts et refund
order_items['price'] = order_items['price'].astype(float)
payments['amount'] = payments['amount'].astype(float)
returns['refund'] = returns['refund'].astype(float)

#verification de doublons pour les colonnes 
print(customers.duplicated().sum())
print(categories.duplicated().sum())
print(employees.duplicated().sum())
print(order_items.duplicated().sum())
print(orders.duplicated().sum())
print(payments.duplicated().sum())
print(products.duplicated().sum())
print(promotions.duplicated().sum())
print(returns.duplicated().sum())
print(shipments.duplicated().sum())
print(stores.duplicated().sum())
print(suppliers.duplicated().sum())

#vérification finale 

print(customers.dtypes)
print(orders.dtypes)
print(order_items.dtypes)
print(payments.dtypes)
print(returns.dtypes)

#Vérification des valeurs aberrantes 
print(customers['signup_date'].min(), customers['signup_date'].max())
print(order_items['price'].min(), order_items['price'].max())


#vérification que toutes les colonnes numériques sont correctes 

# Colonnes numériques à vérifier
# Vérification min, max, mean, median pour chaque table
num_cols_order_items = ['price', 'qty']
for col in num_cols_order_items:
    print(f"order_items - {col}: min={order_items[col].min()}, max={order_items[col].max()}, mean={order_items[col].mean()}, median={order_items[col].median()}")

num_cols_payments = ['amount']
for col in num_cols_payments:
    print(f"payments - {col}: min={payments[col].min()}, max={payments[col].max()}, mean={payments[col].mean()}, median={payments[col].median()}")

num_cols_returns = ['refund']
for col in num_cols_returns:
    print(f"returns - {col}: min={returns[col].min()}, max={returns[col].max()}, mean={returns[col].mean()}, median={returns[col].median()}")

num_cols_employees = ['salary']
for col in num_cols_employees:
    print(f"employees - {col}: min={employees[col].min()}, max={employees[col].max()}, mean={employees[col].mean()}, median={employees[col].median()}")

# CORRECTION DES RELATIONS
# ========================

valid_orders = set(order_items['order_id'])

orders = orders[orders['order_id'].isin(valid_orders)]
payments = payments[payments['order_id'].isin(valid_orders)]

# =========================
# CORRECTION DATA QUALITY
# =========================

# 1️⃣ Garder seulement les commandes ayant des articles
valid_orders = set(order_items['order_id'])

orders = orders[orders['order_id'].isin(valid_orders)]
payments = payments[payments['order_id'].isin(valid_orders)]

print("✅ Filtrage : suppression des commandes sans articles")


