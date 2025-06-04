#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue May 13 14:00:31 2025

@author: mcerdeiro
"""
from sklearn.datasets import load_iris
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn import metrics
from sklearn.metrics import accuracy_score, confusion_matrix

iris = load_iris(as_frame = True)

data = iris.frame
X = iris.data
Y = iris.target

iris.target_names
diccionario = dict(zip( [0,1,2], iris.target_names))
#%% GUIA DE EJERCICIOS
# 1)
print(data.head())
# 2)
plt.figure(figsize=(10,10))
sns.scatterplot(data = data, x = 'sepal length (cm)' , y =  X['sepal width (cm)'], hue='target', palette='viridis')
plt.savefig('pairplot_iris')

plt.figure(figsize=(10,10))
sns.scatterplot(data=data, x='petal length (cm)', y='petal width (cm)', hue='target', palette='viridis')
plt.title('Largo vs Ancho del Pétalo por especie')
plt.savefig('petal_plot.png')
plt.show()
#%% 3)a
k_values = [1, 3, 5, 10, 20]

for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X, Y)  # Entrenamos con todos los datos
    y_pred = knn.predict(X)  # Predecimos sobre los mismos datos
    matriz = confusion_matrix(Y,y_pred)
    exactitud = accuracy_score(Y,y_pred)
    print(f'k={k}, Exactitud: {exactitud:.2f}')
#%% 3)b, solo info de los petalos
X_petal = X[['petal length (cm)', 'petal width (cm)']]

for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_petal, Y)
    y_pred = knn.predict(X_petal)
    matriz = confusion_matrix(Y,y_pred)
    exactitud = accuracy_score(Y,y_pred)
    print(f'k={k}, Exactitud (solo pétalos): {exactitud:.2f}')
#%% solo info de los sepalos
X_sepal = X[['sepal length (cm)', 'sepal width (cm)']]

for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_sepal, Y)
    y_pred = knn.predict(X_sepal)
    matriz = confusion_matrix(Y,y_pred)
    exactitud = accuracy_score(Y,y_pred)
    print(f'k={k}, Exactitud (solo sepalos): {exactitud:.2f}')
#%% 4)a
import numpy as np

# Crear grid para visualización
x_min, x_max = X_petal.iloc[:, 0].min() - 1, X_petal.iloc[:, 0].max() + 1
y_min, y_max = X_petal.iloc[:, 1].min() - 1, X_petal.iloc[:, 1].max() + 1
xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.02),
                     np.arange(y_min, y_max, 0.02))

# Entrenar modelo solo con pétalos
knn = KNeighborsClassifier(n_neighbors=1)
knn.fit(X_petal, Y)

# Predecir para cada punto del grid
Z = knn.predict(np.c_[xx.ravel(), yy.ravel()])
Z = Z.reshape(xx.shape)

# Graficar
plt.figure(figsize=(10,8))
plt.contourf(xx, yy, Z, alpha=0.4)
sns.scatterplot(x='petal length (cm)', y='petal width (cm)', hue='target', data=data, palette='viridis')
plt.title('Fronteras de decisión KNN (k=1) - Pétalos')
plt.xlabel('Largo del pétalo (cm)')
plt.ylabel('Ancho del pétalo (cm)')
plt.savefig('decision_boundary.png')
plt.show()
#%% b
# Elegimos k=1 basado en los resultados (puedes cambiar)
knn_final = KNeighborsClassifier(n_neighbors=1)

# Entrenamos con todos los datos de pétalos
knn_final.fit(X_petal, Y)

# Crear un DataFrame en lugar de un array NumPy
nueva_flor_df = pd.DataFrame([[4.8, 1.5]], columns=['petal length (cm)', 'petal width (cm)'])

# Realizar la predicción
clase_predicha = knn_final.predict(nueva_flor_df)[0]
especie_predicha = iris.target_names[clase_predicha]

print(f"Clase predicha: {clase_predicha} ({especie_predicha})")
