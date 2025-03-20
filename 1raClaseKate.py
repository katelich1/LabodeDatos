


#%% random
import random
random.seed(4)
prueba=random.random()
print(prueba)
prueba2=random.random()
print(prueba2)

#%% math
import math
a=math.sqrt(2)
print(a)
b=math.exp(3)
print(b)
c=math.cos(90)
print(c)
d=math.gcd(15,12)
print(d)

#%% txt
filename ='datame.txt'
f = open(filename,'rt') # o with open('datame.txt','rt') as file ... dara=file.read(), con with open evito el close()
data = f.read()
f.close() #por prolijidad siempre que lo abrimos lo cerramos, sobre todo si hacemos una escritura

a="Este 2025 retomamos nuestras ya clásicas charlas Datame\n"
b="Sin presupuesto no hay universidad" 

nueva_data = a + data + b #o en 2 lineas, primero a + data y abajo nueva_data + b

datame = open("datame_2025.txt","w") 
datame.write(nueva_data)
datame.close()

#para leer linea por linea
# with open(nombre_ar,'rt') as file:
#     for line in file:
#         ...

#%% csv
nombre_archivo = 'cronograma_sugerido.csv'
lista_materias = []
with open(nombre_archivo,'rt') as file:
    for line in file:
        datos_linea = line.split(',')
        print(datos_linea[1])
        lista_materias.append(datos_linea[1]) 
print(lista_materias) #aca me sobra "asignatura"

#%% csv otra forma, aca esta bien la lista de materias
import csv
nombre_archivo = 'cronograma_sugerido.csv'
lista_materias = []
#si la 1ra fila son encabezados, podemos guardarlos asi
f = open(nombre_archivo)
filas = csv.reader(f)
encabezado = next(filas) #un paso en iterador
for fila in filas:
    lista_materias.append(fila[1]) 
print(lista_materias) #aca me sobra "asignatura"
f.close()

#%% EJERCICIOS

#1 GENERALA
import random
lista = []
i = 0
while i<5 :
    num = random.randint(1,6)
    lista.append(num)
    i +=1
print(lista)
##SEGUIR

#%% matrices
import numpy as np
M1 = np.array([[0,1,2,3],[4,5,6,7]])
e1 = 2
# def pisar_elemento(M,e):
##HACER
    
#%% pandas
#1
import pandas as pd
import numpy as np
d = {'nombre':['Antonio', 'Brenda', 'Camila', 'David', 'Esteban', 'Felicitas'], 'apellido': ['Restrepo', 'Saenz', 'Torres', 'Urondo', 'Valdes', 'Wainstein'], 'lu': ['78/23', '449/22', '111/24', '1/21', '201/06', '47/20'], 'nota1': [9, 7, 7, 4, 3, np.nan], 'nota2': [10, 6, 7, 8, 5, np.nan], 'aprueba': [True, True, True, False, False, np.nan]}
df = pd.DataFrame(data = d) # creamos un df a partir de un diccionario
df.set_index('lu', inplace = True) # seteamos una columna como index
print(df[['nombre','apellido']])
print(df.loc['449/22'])
print(df.iloc[2:4])        
print(df.loc['201/06','nombre'])
libretas = d['lu']
notas_1er_ex = d['nota1']
M = np.array([libretas,notas_1er_ex])
df2 = pd.DataFrame(data = M)
print(df2) #ok pero fea
#2
values = {"aprueba": False}
df.fillna(value=values)
df.replace({'nombre': {'David': 'Daniel'}}) 

df['promedio'] = (df['nota1'] + df['nota2'])/2
print(df)
df.drop(['aprueba'], axis = 1)
#TERMINAR
#3
df[df['nota1']>=6]["nombre"]

df[ (df['nota1']>=6) & (df['nota2']>=6)]
len(df[ (df['nota1']>=6) & (df['nota2']>=6)])
df[ (df['nota1']>=6) & (df['nota2']>=7)]
df[ (df['nota1']==7)]
df[ (df['nota2']<=7) & df['aprueba']]
df[(df['nota2'] <=6) | (df['nota1'] <=6)]
df[(df['nota2'].notna()) & df['nota1'].notna()]
df['nota1'].value_counts(dropna = False)
df.loc[df['nota1'] > 4, 'nota1'] = 0
print(df)

#%% arboles de la ciudad
import pandas as pd
archivo = 'arbolado-en-espacios-verdes.csv'
df = pd.read_csv(fname, index_col = 2)
#HACER

    
