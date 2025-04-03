#%% 
empleado_01 = [[20222333,45,2,20000],[33456234,40,0,25000],[45432345,41,1,10000]]
def superanSalarioActividad01(matriz,umbral):
    res:list[list[int]]=[]
    for filas in matriz:
        if filas[3]>umbral:
            res.append(filas)
    return res
# print(superanSalarioActividad01(empleado_01, 15000))
#no fue dificil implenentar la funcion
empleado_02= empleado_01 +[[43967304,37,0,12000],[42236276,36,0,18000]]
# print(empleado_02)
# print(superanSalarioActividad01(empleado_02, 15000)) # continúa funcionando
#%%
empleado_03 = [[20222333,20000,45,2],[33456234,25000,40,0],[45432345,10000,41,1],[43967304,12000,37,0],[42236276,18000,36,0]]
#La funcion superanSalarioActividad01 ya no funciona para esta matriz porque mi implementación identificaba al salario en la ultima columna, y el orden cambió
def superanSalarioActividad03(matriz,umbral):
    res:list[list[int]]=[]
    for filas in matriz:
        if filas[1]>umbral:
            dni=filas[0]
            salario=filas[1]
            edad=filas[2]
            hijos=filas[3]
            cambio_orden = [dni,edad,hijos,salario]
            res.append(cambio_orden)
    return res
# print (superanSalarioActividad03(empleado_03,15000))
#%%
empleado_04=[[20222333,33456234,45432345,43967304,42236276],[20000,25000,10000,12000,18000],[45,40,41,37,36],[2,0,1,0,0]]
#nignuna de mis funciones anteriores sirve para esta matriz
def superanSalarioActividad04(matriz,umbral):
    i:int=0
    res:list[list[int]]=[]
    while i<len(matriz[0]):
        if matriz[1][i]>umbral: #freno en la columna salarios a comparar
            dni=matriz[0][i]
            salario=matriz[1][i]
            edad=matriz[2][i]
            hijos=matriz[3][i]
            cambio_orden= [dni,edad,hijos,salario]
            res.append(cambio_orden)
        i=i+1
    return res
# print (superanSalarioActividad04(empleado_04, 15000))
#%%
# ACTIVIDAD 05, PREGUNTAS:
    #1)a. Al agregar más filas no hubo problemas, pude usar nuevamente la primera función que creé.
    #1)b. Pero al alterar el orden tuve que hacer otra función, ya que la primera se basaba en una precondición de un orden distinto.
    # La nueva función pasó a basarse en el nuevo orden, pero si el cambio de orden es algo habitual, lo ideal sería una función que 
    # pueda funcionar independientemente del orden de entrada de la matriz. 
    #2) Nuevamente esto fue un problema para la función, ya que el orden del cual hablaba previamente, también se basaba en el orden interno
    # de filas y columnas de la matriz. No solo en el orden de la info. de cada empleado, es decir, el orden entero de la matriz. 
    # Mi 1ra implementación iteraba en las filas, pero si me cambian la forma de representar la matriz pasaría a iterar en las columnas. 
    #3) No entendí la pregunta (?)
        #separar la manera en la que uno guarda los datos frente a como accede a ellos.
