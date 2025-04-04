import pandas as pd
#%% 1
def leer_parque(nombrear,parque):
    df=pd.read_csv(nombrear)
    res:list[dict]=[]
    df_parque= df[df['espacio_ve']==parque]
    i:int=0
    for i in range(len(df_parque)):
        d={}
        fila=df_parque.iloc[i]
        for columna in df_parque:
            d[columna]=fila[columna]
        res.append(d)
    return res
        
print(len(leer_parque('arbolado-en-espacios-verdes.csv','GENERAL PAZ')))
#%%
def especies(lista_arboles):
    res:list=[]
    for dicc in lista_arboles:
        especie = dicc['nombre_com']
        if especie not in res:
            res.append(especie)
    return res
prueba=leer_parque('arbolado-en-espacios-verdes.csv','CENTENARIO')
res=especies(prueba)
print(res)
#%%
def contar_ejemplares(lista_arboles):
    d={}
    for arbol in lista_arboles:
        especie = arbol['nombre_com']
        if especie in d:
            d[especie] += 1
        else:
            d[especie] = 1
    return d
print(contar_ejemplares(prueba)['Laurel'])