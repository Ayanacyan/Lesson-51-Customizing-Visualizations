import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 
import numpy as np

data= pd.read_csv('life.csv')
data.head()

data.isnull().any()

data.info()

sns.set_style('white')
sns.countplot(x=data['continent'])
plt.show()

sns.set_style('dark')
sns.countplot(x=data['continent'])
plt.show()

sns.set_style('whitegrid')
sns.countplot(x=data['continent'])
sns.despine()
plt.show()

sns.set_style('whitegrid')
sns.countplot(x=data['continent'], palette='winter')
plt.show()

sns.set_style('whitegrid')
sns.countplot(x=data['continent'], color='Purple')
plt.show()

sns.set_style('whitegrid')
sns.set_context('paper')
sns.countplot(x=data['continent'], color='Purple')
plt.show()

sns.set_style('whitegrid')
sns.set_context('notebook')
sns.countplot(x=data['continent'], color='Purple')
plt.show()

