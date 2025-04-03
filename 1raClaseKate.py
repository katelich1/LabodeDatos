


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
        lista_materias.append(datos_linea[1]) 
print(lista_materias) #aca me sobra "asignatura"

#%% 1)GENERALA
import random
def generala_tirar():
    lista = []
    i = 0
    que_salio = ""
    while i<5 :
        num = random.randint(1,6)
        lista.append(num)
        i +=1
    ordenada = sorted(lista)
    if generala(ordenada) == True:
        que_salio = "sacaste generala"
    elif poker(ordenada) == True:
        que_salio = "sacaste poker"
    elif ordenada == [1,2,3,4,5] or ordenada == [2,3,4,5,6] or ordenada == [1,3,4,5,6]:
        que_salio = "sacaste escalera"
    elif full(ordenada) == True:
        que_salio = "sacaste full"
    else:
        que_salio = "no salió nada"

    return f"Tirada: {lista} - Resultado: {que_salio}"
# print(generala_tirar())
def full(tirada):
    res:bool=False
    hay_3:bool=False
    hay_2:bool=False
    d = {}
    for num in tirada:
        d[num] = contador(tirada, num)
    for keys in d:
        if d[keys]==3:
            hay_3 = True
        elif d[keys]==2:
            hay_2 = True
    if hay_3 and hay_2:
        res= True
    return res
#alternativa + corta:
# def es_full(tirada):
#     conteo = {num: tirada.count(num) for num in set(tirada)}
#     return sorted(conteo.values()) == [2, 3] or sorted(conteo.values()) == [3, 2]            
        

def generala(tirada):
    res:bool=False
    for num in tirada:
        if contador(tirada,num) == 5:
            res = True
        return res
# alternativa + corta:
# def es_generala(tirada):
#     primer_num = tirada[0]
#     return all(num == primer_num for num in tirada)

def poker(tirada):
    res:bool=False
    for num in tirada:
        if contador(tirada,num) >= 4:
            res = True
    return res
#alternativa + corta:
# def es_poker(tirada):
#     return any(tirada.count(num) >= 4 for num in set(tirada))

def contador(enes:list[int],n:int):
    res:int=0
    for numeros in enes:
        if numeros == n:
            res +=1
    return res
# def apariciones(tirada, num): alternativa mas corta
    #return tirada.count(num)
#%% estudiante
def pertenece(linea, palabra):
    return palabra.lower() in linea.lower()  # Búsqueda insensible a mayúsculas/minúsculas
nombre_archivo = 'datame.txt'
with open(nombre_archivo,'rt') as file:
    for line in file:
        if pertenece(line,"estudiante"):
            print(line.strip()) 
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
#%%
def cuantas_materias(n):
    res:int=0
    if n<3 or n>8:
        return print("ingrese un cuatrimestre válido")
    else:
        f = open(nombre_archivo)
        filas = csv.reader(f)
        next(filas)
        for fila in filas:
            if fila[0]== str(n):
                res += 1
    return res
print(cuantas_materias(5))
#%% 
def materias_cuatrimestre(nombrearchivo,n):
    res:list[dict]=[]
    if n<3 or n>8:
        return print("ingrese un cuatrimestre válido")
    else:
        f = open(nombrearchivo)
        filas = csv.reader(f)
        next(filas)
        for fila in filas:
            if fila[0]==str(n):
                d={}
                d["Cuatrimestre"]=n
                d["Asignatura"]=fila[1]
                d["Correlatividad de Asignaturas"]=fila[2]
                res.append(d)
    return res
# print(materias_cuatrimestre("cronograma_sugerido.csv", 3))
    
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
fname = 'arbolado-en-espacios-verdes.csv'
df = pd.read_csv(fname, index_col = 2)
df_Jacaranda=df[df['nombre_com'] == 'Jacarandá']
df_PaloB = df[df['nombre_com'].str.contains('Palo borracho')]
can_Jacaranda = len(df_Jacaranda)
cant_PaloB = len(df_PaloB)
print(f'hay {can_Jacaranda} Jacarandás y {cant_PaloB} Palos Borrachos')  
alt_max_J = df_Jacaranda['altura_tot'].max()
alt_max_PB = df_PaloB['altura_tot'].max()
print(f'La altura máxima del Jacarandá es {alt_max_J} y la del Palo Borracho es {alt_max_PB}')

alt_min_J = df_Jacaranda['altura_tot'].min()
alt_min_PB = df_PaloB['altura_tot'].min()
print(f'La altura mínima del Jacarandá es {alt_min_J} y la del Palo Borracho es {alt_min_PB}')

alt_prom_J = df_Jacaranda['altura_tot'].mean()
alt_prom_PB = df_PaloB['altura_tot'].mean()
print(f'La altura promedio del Jacarandá es {alt_prom_J} y la del Palo Borracho es {alt_prom_PB}')
#%%
def cantidad_nativos(parque):
    cant = len(df[(df['espacio_ve']==parque) & (df['origen']=='Nativo/Autóctono')])
    return cant
