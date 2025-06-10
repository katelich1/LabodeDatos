# -*- coding: utf-8 -*-
"""
Created on Mon Jun  9 14:05:35 2025

@author: katel
"""
from sklearn.datasets import load_iris
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn import tree
import pandas as pd
#%%

carpeta = r"C:\Users\katel\Escritorio\LABONOGIT\Clase 16 - Archivos+Script-20250602"
arboles = pd.read_csv(carpeta+"\\arboles.csv")
#%% 1) Histogramas ME QUEDARON RE FEOS
plt.figure(figsize=(8,6))
sns.histplot(data=arboles, x ='altura_tot', bins=20,hue='nombre_com', stat='probability', common_norm=False)
plt.title('Distribución de altura total de los árboles')
plt.xlabel('Altura total (m)')
plt.ylabel('Cantidad de árboles')
plt.show()
#%%
plt.figure(figsize=(8,6))
sns.histplot(data=arboles, x ='diametro', bins=20,hue='nombre_com', stat='probability', common_norm=False)
plt.title('Distribución de diámetro de los árboles')
plt.xlabel('Diámetro')
plt.ylabel('Cantidad de árboles')
plt.show()
#%%
plt.figure(figsize=(8,6))
sns.histplot(data=arboles, x ='inclinacio', bins=20,hue='nombre_com', stat='probability', common_norm=False)
plt.title('Distribución de inclinación de los árboles')
plt.xlabel('Inclinación')
plt.ylabel('Cantidad de árboles')
plt.show()
#%% 2) Scatterplot
plt.figure(figsize=(8,6))
data_ceibo= arboles[arboles['nombre_com']=='Ceibo']
data_jacaranda= arboles[arboles['nombre_com']=='Jacarandá']
data_pindo= arboles[arboles['nombre_com']=='Pindó']
data_eucaliptus= arboles[arboles['nombre_com']=='Eucalipto']
color_ceibo = '#ae75e4' #lila
color_jacarandá = '#75e4ab' #verde agua
color_pindo = '#ffb35a' #naranja
color_eucalipto = '#FFFF00' #amarillo
transparencia = 0.2
plt.scatter(data=data_eucaliptus,x='diametro',y='altura_tot', alpha= transparencia, c=color_eucalipto, label = 'Eucalipto',s=10)
plt.scatter(data=data_ceibo,x='diametro',y='altura_tot', alpha= transparencia, c=color_ceibo, label = 'Ceibo',s=10)
plt.scatter(data=data_jacaranda,x='diametro',y='altura_tot', alpha= transparencia, c=color_jacarandá, label = 'Jacarandá',s=10)
plt.scatter(data=data_pindo,x='diametro',y='altura_tot', alpha= transparencia, c=color_pindo, label = 'Pindó',s=10)
plt.title('Relación entre diámetro y altura total')
plt.xlabel('Diámetro')
plt.ylabel('Altura total')
plt.legend()
#%% 3)
from sklearn.tree import DecisionTreeClassifier, plot_tree
X = arboles[['altura_tot', 'diametro', 'inclinacio']]
y = arboles['nombre_com']
from sklearn.metrics import accuracy_score
# Crear una figura grande para todos los árboles
# distintas profundidades con gini
for d in [3, 5, 10]:
    arbol = DecisionTreeClassifier(criterion='gini', max_depth=d)
    arbol.fit(X, y)
    y_pred = arbol.predict(X)
    acc = accuracy_score(y, y_pred)
    print(f'Depth={d}, Accuracy={acc:.3f}')
    plt.figure(figsize=(12, 8))
    plot_tree(arbol, feature_names=X.columns, class_names=arbol.classes_, filled=True)
    plt.title(f"Profundidad={d}, Criterio=gini")
    plt.show() 
#%% 
# distintas profundidades con informacion/entropia
for d in [3, 5, 10]:
    arbol = DecisionTreeClassifier(criterion='entropy', max_depth=d)
    arbol.fit(X, y)
    y_pred = arbol.predict(X)
    acc = accuracy_score(y, y_pred)
    print(f'Profundidad={d}, Accuracy={acc:.3f}')
    plt.figure(figsize=(12, 8))
    plot_tree(arbol, feature_names=X.columns, class_names=arbol.classes_, filled=True)
    plt.title(f"Profundidad={d}, Criterio=entropy")
    plt.show() 
#%%
# sin todos los atributos
X_reducido = arboles[['altura_tot', 'diametro']]
arbol = DecisionTreeClassifier(max_depth=10)
arbol.fit(X_reducido, y)
y_pred = arbol.predict(X_reducido)
print('Accuracy sin inclinación:', accuracy_score(y, y_pred))
plt.figure(figsize=(12, 8))
plot_tree(arbol, feature_names=X_reducido.columns, class_names=arbol.classes_, filled=True)
plt.title("Árbol teniendo en cuenta altura total y diámetro")
plt.show() 
#%% 4) el árbol de mejor exactitud es el de profundidad 10 con criterio de gini
arbol_final = DecisionTreeClassifier(criterion='gini', max_depth=10)
X = arboles[['altura_tot', 'diametro', 'inclinacio']]
y = arboles['nombre_com']
arbol_final.fit(X, y)
plt.figure(figsize=(12, 8))
plot_tree(arbol_final, feature_names=X.columns, class_names=arbol.classes_, filled=True)
plt.title("Profundidad=10, Criterio=gini")
plt.show() 
#%%
# Atributo del primer nodo (índice 0)
indice_atributo = arbol_final.tree_.feature[0]
nombre_atributo = X.columns[indice_atributo]
print(f"El primer corte usa el atributo: {nombre_atributo}")
#%% 5)
nuevo_arbol = pd.DataFrame([[22, 56, 8]], columns=X.columns)   # altura, diámetro, inclinación
prediccion = arbol_final.predict(nuevo_arbol)
print("El árbol pertenece a la especie:", prediccion[0]) 
