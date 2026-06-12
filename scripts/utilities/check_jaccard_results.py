import pandas as pd

df = pd.read_csv("../results/predictions/facebook_jaccard_5.csv")
print(df.head(20))
print(df["jaccard_score"].describe())