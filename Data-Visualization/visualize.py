import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("mpg.csv")
df = df.dropna()
df["year"] = df["model_year"] + 1900

sns.set_style("whitegrid")

# 1. did cars become more fuel efficient?
yearly = df.groupby("year")["mpg"].mean()
print(yearly.round(1))
plt.figure(figsize=(8, 5))
plt.plot(yearly.index, yearly.values, marker="o")
plt.title("Average mileage improved over the years")
plt.xlabel("Model year")
plt.ylabel("Miles per gallon")
plt.savefig("charts/mpg_by_year.png")
plt.close()

# 2. which region made efficient cars?
region = df.groupby("origin")["mpg"].mean().sort_values()
print(region.round(1))
plt.figure(figsize=(7, 5))
plt.bar(region.index, region.values, color=["grey", "steelblue", "seagreen"])
plt.title("Average mileage by origin")
plt.ylabel("Miles per gallon")
plt.savefig("charts/mpg_by_origin.png")
plt.close()

# 3. heavier cars use more fuel
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="weight", y="mpg", hue="origin")
plt.title("Heavier cars give lower mileage")
plt.savefig("charts/weight_vs_mpg.png")
plt.close()

# 4. engine size mix
cyl = df["cylinders"].value_counts().sort_index()
print(cyl)
plt.figure(figsize=(7, 5))
plt.bar(cyl.index.astype(str), cyl.values)
plt.title("Number of cars by cylinders")
plt.xlabel("Cylinders")
plt.ylabel("Cars")
plt.savefig("charts/cylinders.png")
plt.close()

print("weight/mpg correlation:", round(df["weight"].corr(df["mpg"]), 2))
