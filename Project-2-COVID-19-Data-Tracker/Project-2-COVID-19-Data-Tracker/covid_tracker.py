
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).parent

# Load COVID-19 dataset
df = pd.read_csv(BASE / "covid_data_sample.csv")

# Find top 5 countries
top5 = df.nlargest(5, "total_cases")

print("Top 5 Countries by COVID-19 Cases")
print(top5[["location", "total_cases"]])

# Create bar chart
plt.figure(figsize=(10, 6))
plt.bar(top5["location"], top5["total_cases"])
plt.title("Top 5 Countries by COVID-19 Cases")
plt.xlabel("Country")
plt.ylabel("Total Cases")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(BASE / "covid_chart.png")
plt.show()
