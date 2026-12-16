from mysql.connector import Error
import mysql.connector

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

        # 1. CONSULTA (SELECT con agrupación): Salario promedio por departamento
        print("--- 1. CONSULTA (SELECT): Salario promedio por departamento ---")
        cursor.execute("""
            SELECT Department, COUNT(*) AS Total_Empleados, ROUND(AVG(Annual_Salary), 2) AS Salario_Promedio
            FROM empleados
            GROUP BY Department
            ORDER BY Salario_Promedio DESC
        """)
        for dept, total, promedio in cursor.fetchall():
            print(f"Departamento: {dept:<18} | Empleados: {total:<4} | Promedio: ${promedio:,.2f}")

        # 2. INSERCIÓN (INSERT): Agregar un nuevo empleado de prueba
        print("\n--- 2. INSERCIÓN (INSERT): Nuevo registro ---")
        sql_insert = """
            INSERT INTO empleados (Employee_ID, Full_Name, Job_Title, Department, Business_Unit, 
                                   Gender, Ethnicity, Age, Annual_Salary, Bonus, Country, City)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        nuevo_empleado = ('E99999', 'Kevin Martinez', 'Data Engineer', 'IT', 'Corporate',
                          'Male', 'Latino', 29, 95000.00, 0.10, 'Colombia', 'Bogota')
        cursor.execute(sql_insert, nuevo_empleado)
        connection.commit()
        print(f"Registro insertado correctamente. Filas afectadas: {cursor.rowcount}")

        # 3. ACTUALIZACIÓN (UPDATE): Incrementar salario del empleado recién creado
        print("\n--- 3. ACTUALIZACIÓN (UPDATE): Modificación de salario ---")
        sql_update = "UPDATE empleados SET Annual_Salary = %s, Bonus = %s WHERE Employee_ID = %s"
        cursor.execute(sql_update, (105000.00, 0.15, 'E99999'))
        connection.commit()
        print(f"Salario actualizado para ID E99999. Filas afectadas: {cursor.rowcount}")

        # Verificación puntual del registro modificado
        cursor.execute("SELECT Employee_ID, Full_Name, Job_Title, Annual_Salary, Bonus FROM empleados WHERE Employee_ID = 'E99999'")
        print("Registro verificado:", cursor.fetchone())

        # 4. ELIMINACIÓN (DELETE): Borrar el registro de prueba
        print("\n--- 4. ELIMINACIÓN (DELETE): Limpieza de registro de prueba ---")
        cursor.execute("DELETE FROM empleados WHERE Employee_ID = %s", ('E99999',))
        connection.commit()
        print(f"Registro de prueba eliminado. Filas afectadas: {cursor.rowcount}")

except Error as ex:
    print(f"Error al ejecutar sentencias SQL: {ex}")

finally:
    if connection and connection.is_connected():
        cursor.close()
        connection.close()
        print("\nConexión cerrada correctamente.")