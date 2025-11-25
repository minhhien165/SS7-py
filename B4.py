import pandas as pd
data = {
    "name": ['An', 'Bình', 'Châu', 'Dũng'],
    "age": [20, 22, 19, 25],
    "score": [8.5, 7.0, 9.0, 6.5]
}

df = pd.DataFrame(data)

df["age_group"] = df["age"].apply(lambda x: "Young" if x <= 20 else "Adult")

score_map = {
    8.5: "Excellent",
    7.0: "Good",
    6.5: "Average"
}
df["score"] = df["score"].map(score_map).fillna(df["score"])
df["score"] = [8.5, 7.0, 9.0, 6.5]  
df["score"] = df["score"].astype(int)
df["name"] = df["name"].replace("Bình", "Bình (Updated)")

print(df)