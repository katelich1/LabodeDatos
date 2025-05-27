# Importamos bibliotecas
import pandas as pd
import duckdb as dd

carpeta = r"C:\Users\katel\Escritorio\LABONOGIT\Guía Práctica - SQL - Archivos adjuntos-20250511"

casos       = pd.read_csv(carpeta+"\\casos.csv")
departamento      = pd.read_csv(carpeta+"\\departamento.csv")
grupoetario   = pd.read_csv(carpeta+"\\grupoetario.csv")
provincia      = pd.read_csv(carpeta+"\\provincia.csv")
tipoevento   = pd.read_csv(carpeta+"\\tipoevento.csv")
#%% RESUMEN DE LOS JOIN
# INNER JOIN/JOIN:solo las filas que coinciden en ambas tablas, con condición 'ON'
# NATURAL JOIN: une las tablas usando todas las columnas, no especifica la columna de unión, lo une x la que tiene mismo nomrbe 
# LEFT OUTER JOIN: deja la tabla de la izq y suma las coincidencias con al derecha (rellena con nulls)
# RIGHT OUTER JOIN: idem pero invirtiendo izq/der
# FULL OUTER JOIN: todo de ambas tablas, coincidan o no, rellenando con nulls también
#&& A
#%% a
consultaSQL = """
               SELECT descripcion
               FROM departamento;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% b
consultaSQL = """
               SELECT DISTINCT descripcion
               FROM departamento;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% c
consultaSQL = """
               SELECT DISTINCT id, descripcion
               FROM departamento;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% d
consultaSQL = """
               SELECT DISTINCT *
               FROM departamento;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% e
consultaSQL = """
               SELECT DISTINCT id AS codigo_depto, descripcion AS nombre_depto
               FROM departamento;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% f
consultaSQL = """
               SELECT DISTINCT *
               FROM departamento
               WHERE id_provincia = '54' ;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% g
consultaSQL = """
               SELECT DISTINCT *
               FROM departamento
               WHERE id_provincia = '54' OR id_provincia='78' OR id_provincia='86';
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% h
consultaSQL = """
               SELECT DISTINCT *
               FROM departamento
               WHERE id_provincia >=50 AND id_provincia <=59;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% B
#%% a
consultaSQL = """
                SELECT d.id, d.descripcion AS departamento, p.descripcion AS provincia
                FROM departamento AS d
                INNER JOIN provincia AS p
                ON d.id_provincia = p.id;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% b lo mismo que el a (???)
consultaSQL = """
                SELECT d.id, d.descripcion AS departamento, p.descripcion AS provincia
                FROM departamento AS d
                INNER JOIN provincia AS p
                ON d.id_provincia = p.id;
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% c
consultaSQL = """
                SELECT d.id, d.descripcion AS departamento
                FROM departamento AS d
                INNER JOIN provincia AS p
                ON d.id_provincia = p.id
                WHERE p.descripcion = 'Chaco';
              """
dataframeResultado = dd.sql(consultaSQL).df()
#%% d
casosEnBSAS = dd.sql( """
                SELECT d.id, d.descripcion AS departamento
                FROM departamento AS d
                INNER JOIN provincia AS p
                ON d.id_provincia = p.id
                WHERE p.descripcion = 'Buenos Aires';
              """).df()
casosEnBSASQueSuperan10 = dd.sql("""
                SELECT d.id, d.descripcion AS departamento, c.cantidad
                FROM departamento AS d
                INNER JOIN casos AS c
                ON d.id = c.id_depto
                WHERE c.cantidad >10;
              """).df()
dataframeResultado = casosEnBSASQueSuperan10
#%% C
#%% a
consultaSQL = """ SELECT d.id, d.descripcion
FROM departamento AS d
LEFT OUTER JOIN (
    SELECT id_depto, SUM(cantidad) AS total_casos
    FROM casos 
    GROUP BY id_depto) AS c ON d.id=c.id_depto
WHERE total_casos = 0 OR total_casos IS NULL; """
dataframeResultado = dd.sql(consultaSQL).df()
#%% b
consultaSQL= """ SELECT te.id, te.descripcion
FROM tipoevento AS te
LEFT OUTER JOIN casos AS c ON te.id = c.id_tipoevento
WHERE c.cantidad = 0 OR c.cantidad IS NULL;"""
dataframeResultado = dd.sql(consultaSQL).df()
#%% D
#%% a
consultaSQL = """SELECT SUM(cantidad) AS total_casos
FROM casos;"""
dataframeResultado = dd.sql(consultaSQL).df()
#%% b
consultaSQL= """SELECT te.descripcion, c.anio, SUM(c.cantidad) AS cantidad_total
FROM casos AS c
JOIN tipoevento AS te ON c.id_tipoevento=te.id
GROUP BY te.descripcion, c.anio 
ORDER BY te.descripcion ASC, c.anio ASC;"""
#el orden del group by no afecta
dataframeResultado = dd.sql(consultaSQL).df()
#%% c
consultaSQL= """SELECT te.descripcion, c.anio, SUM(c.cantidad) AS cantidad_total
FROM casos AS c
JOIN tipoevento AS te ON c.id_tipoevento=te.id
WHERE c.anio = 2019
GROUP BY te.descripcion, c.anio 
ORDER BY te.descripcion ASC, c.anio ASC;"""
dataframeResultado = dd.sql(consultaSQL).df()
#%% d
deptos_provincias = dd.sql( """SELECT d.id, d.descripcion, d.id_provincia
FROM departamento AS d
JOIN provincia AS p ON d.id_provincia = p.id;""").df()
consultaSQL=""" SELECT id_provincia, COUNT(id) AS cantidad_de_deptos
FROM deptos_provincias
GROUP BY id_provincia
ORDER BY id_provincia;"""
dataframeResultado = dd.sql(consultaSQL).df()
#%% e
casos_deptos_2019=dd.sql("""SELECT c.id_depto, c.anio, SUM(c.cantidad) AS cantidad_total
                         FROM casos AS c
                         WHERE c.anio = 2019
                         GROUP BY c.id_depto, c.anio
                         ORDER BY cantidad_total;""").df()
#%% f
casos_deptos_2020=dd.sql("""SELECT c.id_depto, c.anio, SUM(c.cantidad) AS cantidad_total
                         FROM casos AS c
                         WHERE c.anio = 2020
                         GROUP BY c.id_depto, c.anio
                         ORDER BY cantidad_total DESC;""").df()
#%% g
promedio_p_anio=dd.sql("""SELECT p.descripcion AS provincia, c.anio, AVG(c.cantidad) AS promedio_casos
                       FROM casos AS c
                       JOIN departamento AS d ON c.id_depto = d.id
                       JOIN provincia AS p ON d.id_provincia=p.id
                       GROUP BY p.descripcion, c.anio
                       ORDER BY p.descripcion ASC, c.anio ASC;""").df()
#%% h
max_por_prov_y_anio=dd.sql("""SELECT p.descripcion AS provincia, c.anio, MAX(c.cantidad) AS maximo
                           FROM casos AS c
                           JOIN departamento AS d ON d.id=c.id_depto
                           JOIN provincia AS p ON d.id_provincia=p.id
                           GROUP BY p.descripcion, c.anio;""").df()
#%%i
datos_bsas=dd.sql("""SELECT SUM(c.cantidad) AS total, MAX(c.cantidad) AS maximo, MIN(c.cantidad) AS minimo, AVG(c.cantidad) AS promedio, c.anio, p.descripcion
                  FROM casos AS c
                  JOIN departamento AS d ON d.id=c.id_depto
                  JOIN provincia AS p ON p.id=d.id_provincia
                  WHERE p.descripcion='Buenos Aires' AND c.anio=2019
                  GROUP BY p.id, p.descripcion, c.anio;""").df()
#para q no me tire que un valor no es importante, agregarlo en el GROUP BY
# el WHERE debe ir despues del JOIN porque llamo cosas que uso luego de unir las tablas
#%%j
datos_bsas_mayoresAmil=dd.sql("""SELECT SUM(c.cantidad) AS total, MAX(c.cantidad) AS maximo, MIN(c.cantidad) AS minimo, AVG(c.cantidad) AS promedio, c.anio, p.descripcion
                  FROM casos AS c
                  JOIN departamento AS d ON d.id=c.id_depto
                  JOIN provincia AS p ON p.id=d.id_provincia
                  WHERE p.descripcion='Buenos Aires' AND c.anio=2019
                  GROUP BY p.id, p.descripcion, c.anio
                  HAVING SUM(c.cantidad) > 1000;""").df()
#HAVING → filtra después de agrupar (sobre agregaciones como SUM o AVG).
#da vacio, esta ok? no se...
#%%k
deptos_prov_2019_2020=dd.sql("""SELECT d.descripcion AS departamento, p.descripcion AS provincia, c.anio, AVG(c.cantidad) AS promedio 
                             FROM casos AS c
                             JOIN departamento AS d ON d.id=c.id_depto
                             JOIN provincia AS p ON p.id=d.id_provincia
                             WHERE c.anio=2019 OR c.anio=2020
                             GROUP BY p.descripcion, d.descripcion, c.anio
                             ORDER BY p.descripcion ASC, d.descripcion ASC;""").df() 
#%%l
tabla_2019_2020=dd.sql("""SELECT te.descripcion, d.id AS id_depto, d.descripcion AS departamento, p.id AS id_prov, p.descripcion AS provincia, SUM(CASE WHEN c.anio = 2019 THEN 1 ELSE 0 END) AS total_casos_2019,
    SUM(CASE WHEN c.anio = 2020 THEN 1 ELSE 0 END) AS total_casos_2020
                 FROM casos AS c
                 JOIN departamento AS d ON d.id=c.id_depto
                 JOIN provincia AS p ON p.id=d.id_provincia
                 JOIN tipoevento AS te ON te.id=c.id_tipoevento
                 GROUP BY te.descripcion,d.id,d.descripcion,p.id, p.descripcion;""").df()
#%% E
#%% a
total_casos_por_depto=dd.sql("""SELECT descripcion, id_depto, departamento, id_prov, provincia, SUM(total_casos_2019 + total_casos_2020) AS total_casos
FROM tabla_2019_2020
GROUP BY descripcion, id_depto, departamento, id_prov, provincia;""").df()
depto_con_mas_casos=dd.sql("""SELECT departamento, total_casos
                           FROM total_casos_por_depto
                           WHERE total_casos>=ALL(
                               SELECT total_casos
                               FROM total_casos_por_depto
                               );""").df()
#%% b
casos_asociados=dd.sql("""SELECT te.descripcion
                       FROM tipoevento AS te
                       WHERE te.id = ANY (SELECT id_tipoevento
                                        FROM casos);""").df()
#%% F
#%% a
casos_asociados_v2=dd.sql("""SELECT te.descripcion
                       FROM tipoevento AS te
                       WHERE te.id IN (SELECT id_tipoevento
                                        FROM casos);""").df()
#%% b
casos_NO_asociados=dd.sql("""SELECT te.descripcion
                       FROM tipoevento AS te
                       WHERE te.id NOT IN (SELECT id_tipoevento
                                        FROM casos);""").df()
#%% G
#%% a
casos_asociados_v3=dd.sql("""SELECT te.descripcion
                       FROM tipoevento AS te
                       WHERE EXISTS (SELECT c.id_tipoevento
                                        FROM casos AS c
                                        WHERE te.id = c.id_tipoevento);""").df()
#%% b
casos_NO_asociados_v2=dd.sql("""SELECT te.descripcion
                       FROM tipoevento AS te
                       WHERE NOT EXISTS (SELECT c.id_tipoevento
                                        FROM casos AS c
                                        WHERE te.id = c.id_tipoevento);""").df()
#%% H
#%% a 
por_prov=dd.sql("""SELECT id_prov, provincia, SUM(total_casos_2019) AS casos_2019, SUM(total_casos_2020) AS casos_2020,
                FROM tabla_2019_2020
                GROUP BY id_prov, provincia;""").df()
mayo_al_prom_2019=dd.sql("""SELECT  id_prov, provincia, casos_2019
                    FROM por_prov
                    WHERE casos_2019 > (
                        SELECT AVG(total)
                        FROM (
                            SELECT SUM(total_casos_2019) AS total
                            FROM tabla_2019_2020
                            GROUP BY id_prov
        )
    );
""").df()
mayo_al_prom_2020 = dd.sql("""
    SELECT id_prov, provincia, casos_2020
    FROM por_prov
    WHERE casos_2020 > (
        SELECT AVG(total)
        FROM (
            SELECT SUM(total_casos_2020) AS total
            FROM tabla_2019_2020
            GROUP BY id_prov
        )
    );
""").df()
#%% b 
mayor_a_corrientes_2019=dd.sql("""SELECT id_prov, provincia, casos_2019
                               FROM por_prov
                               WHERE casos_2019>(
                                   SELECT casos_2019
                                   FROM por_prov
                                   WHERE provincia='Corrientes');""").df()
mayor_a_corrientes_2020=dd.sql("""SELECT id_prov, provincia, casos_2020
                               FROM por_prov
                               WHERE casos_2020>(
                                   SELECT casos_2020
                                   FROM por_prov
                                   WHERE provincia='Corrientes');""").df() 
#%% I
#%% a 
lista_deptos=dd.sql("""SELECT id, descripcion
                    FROM departamento
                    ORDER BY descripcion DESC, id ASC;""").df()   
#%% b
provincias_con_m=dd.sql("""SELECT descripcion
                        FROM provincia
                        WHERE descripcion LIKE 'M%' ;""").df()
#%% c
provincias_con_s_y_a=dd.sql("""SELECT descripcion
                        FROM provincia
                        WHERE descripcion LIKE 'S___a%' ;""").df()    
#%% d
provincias_terminan_a=dd.sql("""SELECT descripcion
                        FROM provincia
                        WHERE descripcion LIKE '%a' ;""").df()
#%% e
provincias_5_letras=dd.sql("""SELECT descripcion
                        FROM provincia
                        WHERE descripcion LIKE '_____' ;""").df()
#%% f
provincias_do=dd.sql("""SELECT descripcion
                    FROM provincia
                    WHERE descripcion LIKE '%do%' OR descripcion LIKE 'Do%';""").df()
#%% g
provincias_do_codigoMenorA30=dd.sql("""SELECT descripcion, id
                    FROM provincia
                    WHERE (descripcion LIKE '%do%' OR descripcion LIKE 'Do%') AND id<30 ;""").df()
#%% h
deptos_san=dd.sql("""SELECT id AS codigo_depto, descripcion AS nombre_depto
                  FROM departamento
                  WHERE descripcion LIKE '%San%' OR descripcion LIKE '%san%'
                  ORDER BY descripcion DESC;""").df()
#%% i
prov_terminaA_cantMas10=dd.sql("""SELECT p.descripcion AS provincia, d.descripcion AS departamento, c.anio AS 'Año', c.semana_epidemiologica, ge.descripcion AS grupo_etario, c.cantidad AS cantidad
                               FROM provincia AS p
                               JOIN departamento AS d ON d.id_provincia=p.id
                               JOIN casos AS c ON c.id_depto=d.id
                               JOIN grupoetario AS ge ON ge.id=c.id_grupoetario
                               WHERE (p.descripcion LIKE '%a' AND c.cantidad>10)
                               ORDER BY c.cantidad DESC, p.descripcion ASC, d.descripcion ASC, c.anio ASC, ge.descripcion ASC;""").df()
#%%% j
max_cantidad = prov_terminaA_cantMas10['cantidad'].max()
idem_pero_max = prov_terminaA_cantMas10[prov_terminaA_cantMas10['cantidad'] == max_cantidad]
#%% J
#%% a
sin_tildes_deptos=dd.sql("""SELECT id,
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(REPLACE(descripcion,'á','a'),
               'é', 'e'),
               'í', 'i'),
               'ó', 'o'),
               'ú', 'u'),
               'Á', 'A'),
               'É', 'E'),
               'Í', 'I'),
               'Ó', 'O'),
               'Ú', 'U') AS descripcion_sin_tilde
FROM departamento
ORDER BY descripcion_sin_tilde;
""").df()
#%% b
sin_tildes_prov=dd.sql("""SELECT id,
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(
       REPLACE(REPLACE(descripcion,'á','a'),
               'é', 'e'),
               'í', 'i'),
               'ó', 'o'),
               'ú', 'u'),
               'Á', 'A'),
               'É', 'E'),
               'Í', 'I'),
               'Ó', 'O'),
               'Ú', 'U') AS descripcion_sin_tilde
FROM provincia
ORDER BY descripcion_sin_tilde;
""").df()
prov_mayus_sintilde=dd.sql("""SELECT id, UPPER(descripcion_sin_tilde) AS descripcion_mayus_sin_tilde
                           FROM sin_tildes_prov
                           ORDER BY descripcion_mayus_sin_tilde;""").df()
