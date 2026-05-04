import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

df = pd.read_csv("IMDB Dataset (1).csv")
print(df.head(10))
print(df.tail(10))
print(df.isnull().sum())

sns.boxplot(data=df,x="IMDB_Rating",y="Runtime")
plt.show()

sns.countplot(data=df,x = "Ratings",hue="no. of movies")
plt.show()
