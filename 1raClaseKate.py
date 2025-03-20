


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


        
