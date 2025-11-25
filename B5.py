import pandas as pd

data = {
    "name": ['An', 'Bình', 'Châu', 'Dũng', 'Hà'],
    "age": [20, 22, 20, 25, 22],
    "score": [8.5, 7.0, 9.0, 6.5, 8.0]
}

df = pd.DataFrame(data)

grouped = df.groupby("age")

result = grouped["score"].agg(["mean", "min", "max"])

print(result)