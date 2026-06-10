import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
df=pd.read_csv("Titanic Dataset.csv")
print(df.head())
print(df.columns)
print(df.isnull())
print(df.dtypes)
print(df['Gender'])
categories=['male','female']
df['Gender_Num']=pd.Categorical(df['Gender'],categories,ordered=True)
Gen_med=np.median(df['Gender_Num'].cat.codes)
print(categories[int(Gen_med)])
print(Gen_med)
categories=['S','C']
df['Emb_Num']=pd.Categorical(df['Embarked'],categories,ordered=True)
Emb_med=np.median(df['Gender_Num'].cat.codes)
print(categories[int(Emb_med)])
print(Emb_med)

#Gender
#Embarked