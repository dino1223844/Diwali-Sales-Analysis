import pandas as pd

# -------------------------------
# LOAD THE DATASET
# -------------------------------

df = pd.read_csv("Diwali Sales Data.csv", encoding="unicode_escape")


# -------------------------------
# BASIC INFORMATION ABOUT DATASET
# -------------------------------

print("Shape of dataset:", df.shape)

print("\nColumn names:")
print(df.columns)

print("\nMissing values:")
print(df.isnull().sum())

print("\nData types:")
print(df.dtypes)


# -------------------------------
# DATA CLEANING
# -------------------------------

# Remove completely empty columns
df = df.drop(columns=["Status", "unnamed1"])

# Remove rows where Amount is missing
df = df.dropna(subset=["Amount"])


# -------------------------------
# INFORMATION AFTER CLEANING
# -------------------------------

print("\nDataset after cleaning:")
print("Shape:", df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())


# -------------------------------
# OVERALL SALES ANALYSIS
# -------------------------------

# 1. Total number of customers
total_customers = df["User_ID"].nunique()
print("\nTotal number of customers:", total_customers)

# 2. Total sales amount
total_sales = df["Amount"].sum()
print("Total sales amount:", total_sales)

# 3. Average order amount
average_order = df["Amount"].mean()
print("Average order amount:", average_order)

# 4. Number of unique products
unique_products = df["Product_ID"].nunique()
print("Number of unique products:", unique_products)

# 5. Total number of orders
total_orders = df["Orders"].sum()
print("Total number of orders:", total_orders)


# -------------------------------
# GENDER ANALYSIS
# -------------------------------

# Number of purchases by gender
gender_purchases = df["Gender"].value_counts()

print("\nPurchases by gender:")
print(gender_purchases)

# Total sales by gender
gender_sales = df.groupby("Gender")["Amount"].sum()

print("\nTotal sales by gender:")
print(gender_sales)

# Average spending by gender
gender_average = df.groupby("Gender")["Amount"].mean()

print("\nAverage spending by gender:")
print(gender_average)


# -------------------------------
# AGE GROUP ANALYSIS
# -------------------------------

# Number of purchases by age group
age_group_purchases = df["Age Group"].value_counts()

print("\nPurchases by age group:")
print(age_group_purchases)

# Total sales by age group
age_group_sales = df.groupby("Age Group")["Amount"].sum().sort_values(ascending=False)

print("\nTotal sales by age group:")
print(age_group_sales)

# Average spending by age group
age_group_average = df.groupby("Age Group")["Amount"].mean().sort_values(ascending=False)

print("\nAverage spending by age group:")
print(age_group_average)

# Age group with the highest sales
highest_sales_age_group = age_group_sales.idxmax()

print("\nAge group with highest sales:", highest_sales_age_group)

# -------------------------------
# MARITAL STATUS ANALYSIS
# -------------------------------

# Number of purchases by marital status
marital_purchases = df["Marital_Status"].value_counts()

print("\nPurchases by marital status:")
print(marital_purchases)

# Total sales by marital status
marital_sales = df.groupby("Marital_Status")["Amount"].sum().sort_values(ascending=False)

print("\nTotal sales by marital status:")
print(marital_sales)

# Average spending by marital status
marital_average = df.groupby("Marital_Status")["Amount"].mean().sort_values(ascending=False)

print("\nAverage spending by marital status:")
print(marital_average)

# -------------------------------
# STATE ANALYSIS
# -------------------------------

# Number of purchases by state
state_purchases = df["State"].value_counts()

print("\nPurchases by state:")
print(state_purchases)

# Total sales by state
state_sales = df.groupby("State")["Amount"].sum().sort_values(ascending=False)

print("\nTotal sales by state:")
print(state_sales)

# Top 5 states by sales
top_5_states = state_sales.head(5)

print("\nTop 5 states by sales:")
print(top_5_states)

# Average spending by state
state_average = df.groupby("State")["Amount"].mean().sort_values(ascending=False)

print("\nAverage spending by state:")
print(state_average)

# -------------------------------
# ZONE ANALYSIS
# -------------------------------

# Number of purchases by zone
zone_purchases = df["Zone"].value_counts()

print("\nPurchases by zone:")
print(zone_purchases)

# Total sales by zone
zone_sales = df.groupby("Zone")["Amount"].sum().sort_values(ascending=False)

print("\nTotal sales by zone:")
print(zone_sales)

# Average spending by zone
zone_average = df.groupby("Zone")["Amount"].mean().sort_values(ascending=False)

print("\nAverage spending by zone:")
print(zone_average)


# -------------------------------
# OCCUPATION ANALYSIS
# -------------------------------

# Number of purchases by occupation
occupation_purchases = df["Occupation"].value_counts()

print("\nPurchases by occupation:")
print(occupation_purchases)

# Total sales by occupation
occupation_sales = df.groupby("Occupation")["Amount"].sum().sort_values(ascending=False)

print("\nTotal sales by occupation:")
print(occupation_sales)

# Top 5 occupations by sales
top_5_occupations = occupation_sales.head(5)

print("\nTop 5 occupations by sales:")
print(top_5_occupations)

# Average spending by occupation
occupation_average = df.groupby("Occupation")["Amount"].mean().sort_values(ascending=False)

print("\nAverage spending by occupation:")
print(occupation_average)

# --------------------------------
# PRODUCT ANALYSIS
# --------------------------------

# Total sales by product category
category_sales = df.groupby("Product_Category")["Amount"].sum().sort_values(ascending=False)

print("\nTotal sales by product category:")
print(category_sales)


# Number of orders by product category
category_orders = df.groupby("Product_Category")["Orders"].sum().sort_values(ascending=False)

print("\nNumber of orders by product category:")
print(category_orders)


# Average spending by product category
category_average = df.groupby("Product_Category")["Amount"].mean().sort_values(ascending=False)

print("\nAverage spending by product category:")
print(category_average)


# Top 10 best-selling products
top_products = df.groupby("Product_ID")["Orders"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 best-selling products:")
print(top_products)

import matplotlib.pyplot as plt

# --------------------------------
# GRAPHS / VISUALIZATION
# --------------------------------

# Sales by Gender
gender_sales = df.groupby("Gender")["Amount"].sum()

plt.figure(figsize=(7, 5))
gender_sales.plot(kind="bar")

plt.title("Total Sales by Gender")
plt.xlabel("Gender")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# --------------------------------
# GRAPH 2 - SALES BY AGE GROUP
# --------------------------------

age_group_sales = df.groupby("Age Group")["Amount"].sum()

plt.figure(figsize=(8, 5))
plt.bar(age_group_sales.index, age_group_sales.values)

plt.title("Total Sales by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)

plt.tight_layout()
plt.show()

# --------------------------------
# GRAPH 3 - SALES BY PRODUCT CATEGORY
# --------------------------------

category_sales = df.groupby("Product_Category")["Amount"].sum().sort_values(ascending=False)

plt.figure(figsize=(9, 5))
plt.bar(category_sales.index, category_sales.values)

plt.title("Total Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.show()

# --------------------------------
# GRAPH 4 - TOP 10 BEST-SELLING PRODUCTS
# --------------------------------

top_products = df.groupby("Product_ID")["Orders"].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 5))
plt.bar(top_products.index, top_products.values)

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Product ID")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()