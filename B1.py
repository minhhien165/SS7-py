import pandas as pd

numbers = [1, 2, 3, 4, 5]
series = pd.Series(numbers)
print("Series:")
print(series)

name = ['An', 'Bình', 'Châu', 'Dũng']
score = [8.5, 7.0, 6.5, 9.0]

data = {'name': name, 'score': score}
df = pd.DataFrame(data)

print("DataFrame info:")
df.info()

print("DataFrame describe:")
print(df.describe())
