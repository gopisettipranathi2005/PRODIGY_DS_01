import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("world_population.csv")

print(df.head())

# -------- Bar Chart --------
continent_population = df.groupby("Continent")["2022 Population"].sum()

plt.figure(figsize=(10,6))
sns.barplot(x=continent_population.index, y=continent_population.values)

plt.title("Population Distribution by Continent")
plt.xlabel("Continent")
plt.ylabel("Population")

# Save image
plt.savefig("population_bar_chart.png")

plt.show()


# -------- Histogram --------
plt.figure(figsize=(10,6))

sns.histplot(df["2022 Population"], bins=20, kde=True)

plt.title("Population Distribution Histogram")
plt.xlabel("Population")
plt.ylabel("Frequency")

# Save image
plt.savefig("population_histogram.png")

plt.show()