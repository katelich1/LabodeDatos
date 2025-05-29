#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue May 27 11:53:42 2025

@author: mcerdeiro
"""

import pandas as pd
import numpy as np
from sklearn.neighbors import KNeighborsRegressor
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import mean_squared_error #calculo de error, sumatoria de modulo 2 de las diferencias sobre N(promedio), al cuadrado y con raiz
from sklearn.model_selection import train_test_split
#%%
df = pd.read_csv('alturas.csv')
df=df[['LU', 'Altura (cm)', 'Sexo', 'Altura mama (cm)']]
#%%
knn = KNeighborsRegressor(n_neighbors=5) #df con[[]] porque es la variable 'x', 'y' es la variable a explicar (serie)
knn.fit(df[['Altura mama (cm)']], df['Altura (cm)'])
ypred = knn.predict(df[['Altura mama (cm)']])
mean_squared_error(df['Altura (cm)'], ypred)
np.sqrt(mean_squared_error(df['Altura (cm)'], ypred))
#%%
