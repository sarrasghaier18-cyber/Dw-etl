import pandas as pd
import os

# =========================
# 1. CHARGEMENT DES DONNÉES
# =========================

data_path = "data"

order_items = pd.read_csv(os.path.join(data_path, "order_items.csv"))
orders = pd.read_csv(os.path.join(data_path, "orders.csv"))
payments = pd.read_csv(os.path.join(data_path, "payments.csv"))

print("✅ Données chargées avec succès\n")


# =========================
# 2. VÉRIFICATION DES RELATIONS
# =========================

print("🔎 Vérification des relations")
print("--------------------------------")

# Commandes sans détails articles
orders_set = set(orders['order_id'])
items_set = set(order_items['order_id'])
payments_set = set(payments['order_id'])

missing_in_items = payments_set - items_set
missing_in_orders = orders_set - items_set

print(f"📌 Commandes payées sans articles : {len(missing_in_items)}")
print(f"📌 Commandes sans articles : {len(missing_in_orders)}")

print("\n🧪 Exemples (payments sans items) :", list(missing_in_items)[:10])
print("🧪 Exemples (orders sans items) :", list(missing_in_orders)[:10])


# =========================
# 3. VÉRIFICATION COHÉRENCE BUSINESS
# =========================

print("\n💰 Cohérence paiements vs commandes")
print("------------------------------------")

# Total par commande
order_items['total_price'] = order_items['price'] * order_items['qty']
order_items_total = order_items.groupby('order_id')['total_price'].sum().reset_index()

# Jointure avec payments
orders_payments = payments.merge(order_items_total, on='order_id', how='left')

# Différence
orders_payments['diff'] = orders_payments['amount'] - orders_payments['total_price']

# Statistiques
total = len(orders_payments)
ok = len(orders_payments[orders_payments['diff'] == 0])
error = len(orders_payments[orders_payments['diff'] != 0])

print(f"📊 Total paiements : {total}")
print(f"✅ Cohérents : {ok}")
print(f"❌ Incohérents : {error}")

print("\n⚠️ Exemples anomalies :")
print(orders_payments[orders_payments['diff'] != 0].head(10))


# =========================
# 4. ANALYSE DES ÉCARTS
# =========================

print("\n📊 Analyse des écarts")
print("----------------------")

print("Diff min :", orders_payments['diff'].min())
print("Diff max :", orders_payments['diff'].max())
print("Diff moyenne :", orders_payments['diff'].mean())


# =========================
# 5. CONCLUSION
# =========================

print("\n🧠 Conclusion Data Quality")
print("--------------------------")

if len(missing_in_items) > 0 or len(missing_in_orders) > 0:
    print("⚠️ Problème de relations entre tables")

if error > 0:
    print("⚠️ Incohérences entre paiements et commandes")

if len(missing_in_items) == 0 and len(missing_in_orders) == 0 and error == 0:
    print("✅ Données propres et cohérentes")

print("\n✅ Fin Data Quality Check")