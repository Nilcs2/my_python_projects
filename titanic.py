# -*- coding: utf-8 -*-
"""
Created on Mon Oct  6 19:06:56 2025

@author: Nil
"""

import pandas as pd
import matplotlib.pyplot as plt

titanic = pd.read_csv('https://vincentarelbundock.github.io/Rdatasets/csv/carData/TitanicSurvival.csv')
pd.set_option('display.precision', 2) # format for the floatig point values

titanic.columns = ['name', 'survived', 'sex', 'age', 'class'] # renaming the columns of the datset
print(f'The first five records of the dataset : \n{titanic.head()}') #displaying the first 5 entries of the dataset
print(f'The statistic of the dataset : \n{titanic.describe()}') 
print(f"The statistic of the number of people who survived : \n{(titanic.survived == 'yes').describe()}")
titanic['age'].dropna().hist(bins=20, color='skyblue', edgecolor='black')
plt.title('Age Distribution of Titanic Passengers')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()
