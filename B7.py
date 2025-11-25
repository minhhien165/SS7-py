import pandas as pd

df = pd.DataFrame({
    "name": ["An", "Bình", "Châu"],
    "date": ["2024-01-15", "2023-12-05", "2024-02-20"]
})

df["date"] = pd.to_datetime(df["date"])

df["day"] = df["date"].dt.day
df["month"] = df["date"].dt.month
df["year"] = df["date"].dt.year

df["name"] = df["name"].astype("category")

print(df)
print("\nKiểu dữ liệu của các cột:\n", df.dtypes)