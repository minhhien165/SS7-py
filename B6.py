import pandas as pd

df1 = pd.DataFrame({
    "id": [1, 2, 3],
    "name": ["An", "Bình", "Châu"]
})

df2 = pd.DataFrame({
    "id": [1, 2, 3],
    "score": [8.5, 7.0, 9.0]
})

merged = pd.merge(df1, df2, on="id")
print("Kết quả merge():\n", merged)

df_age = pd.DataFrame({
    "age": [20, 22, 19]
})

result = pd.concat([merged, df_age], axis=1)

print("\nKết quả concat():\n", result)