import pandas as pd

data = {
    'Age': [21, 22, 21, 23, 24, 22, 21, 25, 24, 24]
}

df = pd.DataFrame(data)

mean_val = df['Age'].mean()
median_val = df['Age'].median()
mode_val = df['Age'].mode()[0]

print("Mean:", mean_val)
print("Median:", median_val)
print("Mode:", mode_val)