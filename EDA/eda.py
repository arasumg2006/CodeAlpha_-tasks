import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Questions I want to answer:
# 1. How are the three penguin species different?
# 2. Are male penguins heavier than female penguins?
# 3. Does flipper length go up with body mass?

df = pd.read_csv("penguins.csv")

print(df.head())
print(df.shape)
print(df.dtypes)
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

# only a few rows have missing values, so I drop them
df = df.dropna()
print("Rows after cleaning:", len(df))

print("\nCount of each species:")
print(df["species"].value_counts())

print("\nAverage values by species:")
print(df.groupby("species").mean(numeric_only=True).round(1))

sns.countplot(data=df, x="island", hue="species")
plt.title("Species found on each island")
plt.savefig("charts/species_by_island.png")
plt.close()

sns.boxplot(data=df, x="species", y="body_mass_g", hue="sex")
plt.title("Body mass by species and sex")
plt.savefig("charts/body_mass.png")
plt.close()

sns.scatterplot(data=df, x="flipper_length_mm", y="body_mass_g", hue="species")
plt.title("Flipper length vs body mass")
plt.savefig("charts/flipper_vs_mass.png")
plt.close()

sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation")
plt.tight_layout()
plt.savefig("charts/correlation.png")
plt.close()

# hypothesis test: is male body mass different from female?
male = df[df["sex"] == "MALE"]["body_mass_g"]
female = df[df["sex"] == "FEMALE"]["body_mass_g"]
t, p = stats.ttest_ind(male, female, equal_var=False)
print("\nMale mean:", round(male.mean()), "Female mean:", round(female.mean()))
print("t =", round(t, 2), "p =", p)

r = df["flipper_length_mm"].corr(df["body_mass_g"])
print("Flipper vs mass correlation:", round(r, 2))
