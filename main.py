from mysql.connector import Error
import mysql.connector
import openpyxl

archivo_excel = openpyxl.load_workbook(r'C:\Users\kevim\Downloads\data1.xlsx')
hoja_excel = archivo_excel.active
filas = []
for fila in hoja_excel.iter_rows():
    fila_lista = [celda.value for celda in fila]
    filas.append(tuple(fila_lista))

datos_insertar = filas[1:] 
connection = None

try:
    connection = mysql.connector.connect(
        host='localhost',
        port=3306,
        user='root',
        password='admin', 
        db='mi_db_1'
    )

    if connection.is_connected():
        cursor = connection.cursor()
        sql = """INSERT INTO empleados(Employee_ID, Full_Name, Job_Title,
                 Department, Business_Unit, Gender, Ethnicity, Age, Annual_Salary,
                 Bonus, Country, City) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
        cursor.executemany(sql, datos_insertar)
        if len(datos_insertar) == cursor.rowcount:
            connection.commit()
            print("{} Filas insertadas.".format(cursor.rowcount))
        else:
            connection.rollback()
except Error as ex:
    print("Error en la conexion: {}".format(ex))
finally:
    if connection and connection.is_connected():
        connection.close()
        print("Conexion cerrada.")

