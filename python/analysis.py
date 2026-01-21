## Імпорт даних
import pandas as pd 
import matplotlib.pyplot as plt 

sales = pd.read_csv("data/sales.csv")
customers = pd.read_csv("data/customers.csv")
products = pd.read_csv("data/products.csv")

## Об'єднання таблиць(JOIN=merge)
df = sales.merge(customers, on="customer_id") \
          .merge(products, on="product_id")

print(df.head())

##Додаємо дохід (revenue)
df["revenue"] = df["price"] * df["quantity"]

##Загальний дохід
total_revenue = df["revenue"].sum()
print("Загальний дохід:", total_revenue)

##Дохід по містах 
revenue_by_city = df.groupby("city")["revenue"].sum().sort_values(ascending=False)
print("Дохід по містам:", revenue_by_city)

##Дохід по категоріях
revenue_by_category = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
print("Дохід по категоріях:", revenue_by_category)

##Топ-продукт
revenue_by_product = df.groupby("product")["revenue"].sum()

top_product = revenue_by_product.idxmax()
top_product_revenue = revenue_by_product.max()

print("Топ-продукт:", top_product)
print("Дохід:", top_product_revenue)

##Середній чек по містах
avg_check_by_city = df.groupby("city")["revenue"].mean().sort_values(ascending=False)
print("Середній чек по містам:", avg_check_by_city)

## Графік дохід по містах
plt.figure(figsize=(8, 5))

revenue_by_city.plot(kind="bar")

plt.title("Дохід по містах")
plt.xlabel("Місто")
plt.ylabel("Дохід")

plt.tight_layout()
plt.savefig("charts/revenue_by_city.png")
plt.show()

##Графік дохід по категорія
plt.figure(figsize=(8, 5))

revenue_by_category.plot(kind="bar")

plt.title("Дохід по категоріях")
plt.xlabel("Категорія")
plt.ylabel("Дохід")

plt.tight_layout()
plt.savefig("charts/revenue_by_category.png")
plt.show()