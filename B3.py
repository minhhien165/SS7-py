import pandas as pd
import numpy as np

data = {
    "name": ['An', 'Bình', 'Châu', 'Dũng'],
    "age": [20, None, 19, None],
    "score": [8.5, None, 9.0, 6.5]
}

df = pd.DataFrame(data)

print("Dữ liệu thiếu:\n", df.isna())
mean_age = df["age"].mean()
df["age"] = df["age"].fillna(mean_age)

df.dropna(inplace=True)
print("\nDữ liệu sau khi xử lý thiếu:\n", df)