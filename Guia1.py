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
# devuelve una lista con todas las caracteristicas (diccionario) de cada arbol del parque indicado
print(len(leer_parque('arbolado-en-espacios-verdes.csv','GENERAL PAZ')))
#%%
def especies(lista_arboles):
    res:list=[]
    for dicc in lista_arboles:
        especie = dicc['nombre_com']
        if especie not in res:
            res.append(especie)
    return res
# devuelve la lista de especies de los arboles que hay en el parque del cual recibi la lista de arboles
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
#%%
import numpy as np
def obtener_alturas(lista_arboles, especie):
    res:list=[]
    for diccionario in lista_arboles:
        if diccionario['nombre_com'] == especie:
            altura = float(diccionario['altura_tot'])
            res.append(altura)
    return res

def alt_jacaranda():
    gralP = obtener_alturas(leer_parque('arbolado-en-espacios-verdes.csv','GENERAL PAZ'), 'Jacarandá')
    cente = obtener_alturas(leer_parque('arbolado-en-espacios-verdes.csv','CENTENARIO'), 'Jacarandá')
    andes = obtener_alturas(leer_parque('arbolado-en-espacios-verdes.csv','ANDES, LOS'), 'Jacarandá')
    maximo_gralp = "{: .2f}".format((max(gralP)))
    promedio_gralp = "{: .2f}".format(sum(gralP) / len(gralP))
    maximo_cente = "{: .2f}".format(max(cente))
    promedio_cente = "{: .2f}".format(sum(cente) / len(cente))
    maximo_andes = "{: .2f}".format(max(andes))
    promedio_andes = "{: .2f}".format(sum(andes) / len(andes))
    filas = np.array([[maximo_gralp,maximo_andes,maximo_cente],[promedio_gralp,promedio_andes,promedio_cente]])
    indices = ['max','prom']
    df = pd.DataFrame(filas,columns = ['General Paz', 'Los Andes','Centenario'], index= indices)
    return df
print(alt_jacaranda())
#%%
def obtener_inclinaciones(lista_arboles,especie):
    res:list=[]
    for diccionario in lista_arboles:
        if diccionario['nombre_com'] == especie:
            inclinacion = float(diccionario['inclinacio'])
            res.append(inclinacion)
    return res
# devuelve la lista de las inclinaciones de la especie indicada en el parque del cual recibi la lista de arboles
def especimen_mas_inclinado(lista_arboles):
    lista_especies = especies(lista_arboles)
    maximo:float=0
    for especie in lista_especies:
        inc = (obtener_inclinaciones(lista_arboles, especie))
        if max(inc)> maximo:
            maximo = max(inc)
            especie_mas = especie
    return especie_mas, maximo
r= leer_parque('arbolado-en-espacios-verdes.csv','CENTENARIO')
es, m = especimen_mas_inclinado(r)
print(f' La especie más inclinada del Parque Centenario es el {es}, con una inclinación de {m} grados')
#%%
def especie_promedio_mas_inclinada(lista_arboles):
    lista_especies = especies(lista_arboles)
    promedio:float=0
    for especie in lista_especies:
        inc = (obtener_inclinaciones(lista_arboles, especie))
        promedio_variable = sum(inc) / len(inc)
        if promedio_variable > promedio:
            promedio = promedio_variable
            especie_mas = especie
    return especie_mas, promedio
r= leer_parque('arbolado-en-espacios-verdes.csv','ANDES, LOS')
es, m = especie_promedio_mas_inclinada(r)
print(f' La especie que en promedio tiene más inclinación del Parque Los Andes es el {es}, con una inclinación de {m} grados')
#%%
data_arboles_veredas=pd.read_csv('arbolado-publico-lineal-2017-2018.csv', usecols= ['nombre_cientifico', 'ancho_acera', 'diametro_altura_pecho','altura_arbol'])
especies_seleccionadas=['Tilia x moltkei','Jacaranda mimosifolia','Tipuana tupu']
data_arboles_parques = pd.read_csv('arbolado-en-espacios-verdes.csv')
df_tipas_parques = data_arboles_parques.loc[data_arboles_parques['nombre_cie']=='Tipuana Tipu',['diametro','altura_tot']].copy()
df_tipas_veredas = data_arboles_veredas.loc[data_arboles_veredas['nombre_cientifico']=='Tipuana tipu', ['diametro_altura_pecho','altura_arbol']].copy()
df_tipas_veredas.columns = ['diametro','altura_tot']
df_tipas_parques['ambiente']='parque'
df_tipas_veredas['ambiente']='vereda'
df_tipas_completo = pd.concat([df_tipas_parques,df_tipas_veredas])
# a simple vista asumo que en un parque logran crecer mas que en la vereda, pero para un analisis real 
# tendria que hacer un promedio de las alturas y los diamentros
df_tipas_completo.to_excel('tipas_completo.xlsx', index=False)
