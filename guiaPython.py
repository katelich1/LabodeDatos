##PYTHON

# %%1
def billete_obelisco():
    e_billete:float = 0.11 #mm
    h_obelisco:float= 67500 #mm
    dias:int=0
    altura_b:float = e_billete
    while altura_b <= h_obelisco :
        dias +=1
        altura_b = (e_billete) * (2**dias)
    return dias
print(billete_obelisco())
# %%2
def geringoso(cadena:str):
    vocales = ['a','e','i','o','u','A','E','I',',O','U']
    cadena_geringosa = "" 
    for c in cadena:
        if c in vocales:
            cadena_geringosa = cadena_geringosa + c + "p" + c
        else :
            cadena_geringosa = cadena_geringosa + c
    return cadena_geringosa
print(geringoso("ayer"))
# %% version con while
def geringosoW(cadena:str):
    vocales = ['a','e','i','o','u','A','E','I',',O','U']
    cadena_geringosa = ""
    i:int=0
    while i<len(cadena):
        if cadena[i] in vocales:
            cadena_geringosa = cadena_geringosa + cadena[i] + "p" + cadena[i]
        else:
            cadena_geringosa = cadena_geringosa + cadena[i]
        i +=1
    return cadena_geringosa
print(geringosoW("ayer"))
# %%3
def pertenece(lista,elem):
    for elementos in lista:
        res = False
        if elementos == elem:
            res = True
    return res
print(pertenece([1,2,3,4],'a'))
# %%4
def mas_larga(lista1,lista2):
    if len(lista1)>len(lista2):
        return lista1
    else:
        return lista2
print(mas_larga("holaalkdfndsklaa","holaaa"))  
# %%5
def rebotes():
    altura_alcanzada:float=0
    altura_inicial:float=100
    i:int=1
    tabla:list[tuple(int,float)]=[] #la tabla es una lista de tuplas, el primer elemento es el nro de rebote y el segundo la altura alcanzada
    while i<11:
            altura_alcanzada = altura_inicial *3/5
            tabla.append((i,altura_alcanzada))
            altura_inicial = altura_alcanzada
            i = i+1
    return tabla
print("Rebote | Altura (m)")
print("-------------------")
for rebote, altura in rebotes():
    print(f"{rebote:6} | {altura: .2f}") 
#:.2f: Especifica que el valor de altura debe formatearse como un número flotante con 2 decimales.
#:6: Especifica que el valor de rebote debe ocupar 6 caracteres de ancho.

# %%6
def mezclar(cadena1,cadena2):
    long:int=len(mas_larga(cadena1,cadena2))
    i:int=0
    res:str=""
    while i<long:
        if i<len(cadena1) and i<len(cadena2):
            res = res + cadena1[i] + cadena2[i]
        elif i<len(cadena1):
            res = res + cadena1[i]
        else:
            res = res + cadena2[i]
        i = i+1
    return res
print(mezclar("Pepe","Josefa"))   
# %%7     
# a
def total():
    tiempo:int=30
    mensual:float=22684.11
    res:float = (tiempo*12)*mensual
    return res
# %%b 
def extra():
    deuda:float=500000
    interes_mensual:float=(5/100)/12
    meses:int=0
    total:float=0
    while deuda>0:
        meses += 1
        interes = deuda * interes_mensual
        deuda += interes
        if meses<=12:
            pago_mensual = 3684.11
        else:
            pago_mensual = 2684.11
        if pago_mensual>deuda:
            total += deuda
            deuda = 0
        else:
            deuda -= pago_mensual
            total += pago_mensual
    return total, meses
monto_total, meses = extra()
print(f"El monto total pagado es ${monto_total: .2f} en {meses} meses")
# %%c 
def ultima_v():
    deuda:float=500000
    pago_extra_mes_comienzo:int=6*12
    pago_extra_mes_fin:int= 9*12 + 11
    meses:int=0
    interes_mensual:float = (5/100)/12
    total:float=0
    while deuda>0:
        meses +=1
        intereses = deuda * interes_mensual
        deuda += intereses
        if pago_extra_mes_comienzo <= meses <= pago_extra_mes_fin :
            pago_mensual = 3684.11
        else :
            pago_mensual = 2684.11
        if pago_mensual>deuda:
            total += deuda
            deuda = 0
        else:
            total += pago_mensual
            deuda -= pago_mensual
    return total, meses
monto_total, meses = ultima_v()
print(f"El monto total pagado es ${monto_total:,.2f} en {meses} meses")
# %%8
def geringoso(cadena:str):
    vocales = ['a','e','i','o','u','A','E','I',',O','U']
    cadena_geringosa = "" 
    for c in cadena:
        if c in vocales:
            cadena_geringosa = cadena_geringosa + c + "p" + c
        else :
            cadena_geringosa = cadena_geringosa + c
    return cadena_geringosa

def traductor_geringoso(lista):
    d:dict={}
    for palabra in lista:
        traduc = geringoso(palabra)
        d[palabra] = traduc
    return d
prueba = ["banana", "manzana", "mandarina"]
print(f"{traductor_geringoso(prueba)}")
# %%9
print("    " + " ".join(f"{i:2}" for i in range(10)))  # " ".join toma esos strings formateados y los une en un solo string, colocando un espacio (" ") entre cada elemento:
print("    " +"-" * 30)

# Filas del 0 al 9
for fila in range(10):
    # Encabezado de fila
    print(f"{fila:2} |", end="") # Con end="", evita el salto de línea, para que el contenido siguiente se imprima en la misma línea (útil para imprimir los resultados de la multiplicación después del |).
    
    for columna in range(10):
        # Calcular producto usando sumas
        producto = 0
        for _ in range(fila): #sumo "fila" veces el valor de mi columna actual
            producto += columna
        
        # Imprimir celda con formato
        print(f"{producto:2}", end=" ")
    print()  # Nueva línea al terminar la fila actual
