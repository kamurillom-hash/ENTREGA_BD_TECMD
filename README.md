================================================================================
PIPELINE ETL Y MANIPULACION DE DATOS: EXCEL A MYSQL CON PYTHON
================================================================================

Este proyecto documenta el flujo completo de extraccion, transformacion, carga 
masiva (ETL) y manipulacion de registros desde un archivo de Microsoft Excel 
(data1.xlsx) hacia una base de datos relacional en MySQL (mi_db_1) utilizando 
Python y MySQL Workbench.

--------------------------------------------------------------------------------
1. REQUISITOS PREVIOS
--------------------------------------------------------------------------------
- Python 3.x
- MySQL Server y MySQL Workbench (puerto 3306)
- Librerias de Python necesarias:
  pip install openpyxl pandas mysql-connector-python

--------------------------------------------------------------------------------
2. ESTRUCTURA DEL PROYECTO
--------------------------------------------------------------------------------
* data1.xlsx
  Dataset fuente con 1,000 registros de empleados y 12 atributos demograficos, 
  laborales y salariales.

* openexcel.py
  Script de lectura inicial de la hoja de calculo mediante openpyxl y 
  conversion de filas a tuplas.

* dataexcel.py
  Script de analisis exploratorio con pandas y limpieza de columnas 
  (anulacion de City y Country).

* main.py
  Script de conexion a MySQL e insercion masiva (executemany) de los 1,000 
  registros en la tabla empleados.

* manipulacion_sql.py
  Script de ejecucion de sentencias SQL (operaciones CRUD: SELECT, INSERT, 
  UPDATE, DELETE) desde Python.

--------------------------------------------------------------------------------
3. FLUJO DE EJECUCION
--------------------------------------------------------------------------------

PASO 1: Lectura y Exploracion del Dataset
- openexcel.py: Carga data1.xlsx con openpyxl y transforma cada fila en una 
  tupla compatible con inserciones SQL.
- dataexcel.py: Inspecciona los tipos de datos (df.info()) y elimina las 
  columnas City y Country en memoria mediante df.drop(columns=['City', 'Country']).

PASO 2: Creacion de la Base de Datos y Tabla Destino
En MySQL Workbench, se creo el esquema mi_db_1 y la tabla empleados:

    CREATE DATABASE IF NOT EXISTS mi_db_1;
    USE mi_db_1;

    CREATE TABLE IF NOT EXISTS empleados (
        Employee_ID VARCHAR(20) PRIMARY KEY,
        Full_Name VARCHAR(150),
        Job_Title VARCHAR(100),
        Department VARCHAR(100),
        Business_Unit VARCHAR(100),
        Gender VARCHAR(20),
        Ethnicity VARCHAR(50),
        Age INT,
        Annual_Salary DECIMAL(12, 2),
        Bonus DECIMAL(5, 2),
        Country VARCHAR(100),
        City VARCHAR(100)
    );

PASO 3: Carga Masiva (main.py)
Ejecuta la conexion a localhost:3306 mediante mysql.connector e inserta por 
lotes los 1,000 registros en mi_db_1.empleados con control transaccional 
(commit / rollback):

    python main.py

PASO 4: Manipulacion SQL desde Python (manipulacion_sql.py)
Ejecuta consultas analiticas y operaciones de escritura parametrizadas 
directamente desde Python:
- SELECT: Calculo de empleados y salario promedio agrupado por departamento 
  (GROUP BY).
- INSERT / UPDATE / DELETE: Ciclo completo de creacion, actualizacion salarial 
  y limpieza de un registro de prueba.

    python manipulacion_sql.py

================================================================================
