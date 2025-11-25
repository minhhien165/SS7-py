import pandas as pd
data = {
    "name": ['An', 'Bình', 'Châu', 'Dũng'],
    "score": [8.9, 7.5, 9.0, 6.5],
    "age": [20, 21, 19, 22]
}
df = pd.DataFrame(data)
print("Các dòng dữ liệu >= 8: ", df.loc[df['score'] >= 8])
print("Iloc: ", df.iloc[:,1])
print("Điểm lớn hơn 7 mà tuổi nhỏ hơn 23: ", df.query('score > 7 and age < 23'))