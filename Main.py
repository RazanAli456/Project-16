import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
df=sns.load_dataset('iris')
print(df.head())
print(df.columns)
print(df['species'])
categories =['setosa','virginica','versicolor']
df['species_num']=pd.Categorical(df['species'],categories,ordered=True)
print(df['species_num'].cat.codes)
median_value = np.median(df['species_num'].cat.codes)
#'setosa','virginica','versicolor'
#species str
