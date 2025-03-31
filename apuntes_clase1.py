#APUNTES 1ra clase

#LISTAS
# formas de copiar
a = [1,2,3]
b = a #mismo puntero
a.append(6)
b.append(6)
# Luego b = [1,2,3,4,5,6,6], en cambio si hago
a = [2,3,[100,101],4]
b = a.copy() #mismo puntero en la lista interna nada más
b == a #True
b is a #False

a.append(5)
# a = [2,3,[100,101],4,5]
# b = [2,3,[100,101],4]

a[2].append(102)
# a = [2,3,[100,101,102],4,5]
# b = [2,3,[100,101,102],4], se agrega tambien porque la lista interna si es la misma para a y para b

# Esto se evita haciendo una copia profunda:
import copy
a = [2,3,[100,101],4]]
b = copy.deepcopy(a) #distinto puntero en todo
a.append(5)
a[2].append(102)
# a = [2,3,[100,101,102],4,5]
# b = [2,3,[100,101],4]

#DICCIONARIOS
d = {clave:valor,clave2:valor2}# claves de tipo inmutable
# dic[clave] = valor (lo devuelve, y sino así lo puedo (re)definir) 
# a partir de tuplas (clave,valor):
     cuadrados = dict([(1,1),(2,4),(3,9)])
    # cuadrados[2] devuelve 4
# funcion "zip"genera tuplas a partir de dos listas:
    cuadrados = dict(zip([1,2,3,4],[1,4,9,16]))

#MODULOS
import random
#random.random() da un num random, pero si quiero fijar ese resultado, uso:
    #random.seed(2), poniendo CUALQUIER num en el parentesis
import math

#ARCHIVOS DE TEXTO
nombre_archivos = 'datame.txt'
f = open(nombre_archivos,'rt')
data = f.read()
f.close()
prtin(data)
#otra forma, te ahorra el close:
with open(nombre_archivos,'rt') as file:
    data = file.read()
#para leer linea x linea:
    for line in file:
        # ...
#para escribir archivos:
with open('datame.txt','rt'):
    data = file.read()
    
    data_nuevo = 'inicio del texto' + data
    data_nuevo = data_nuevo + 'cierre del texto'
    
datame = open("nuevonombre.txt","w")
datame.write(data_nuevo)
datame.close()
        
#CSV, comma separated values
# cada linea de texto es una fila de la planilla, las comas separan columnas
nombre_archivo = 'cronograma_sugerido.csv'
with open(nombre_archivos,'rt') as file:
    for line in file:
        datos_linea = linea.split(',')
        print(datos_linea[1])
        #lista con las materias del cronograma
#MODULO CSV
import csv
f = open(nombre_archivo)
filas = csv.reader(f)
for fila in filas: #iterador
    #...
f.close()
#si la primera fila son encabezados, antes del iterador, hago 1 paso:
encabezado = next(filas)






