import mysql.connector

# Configura los detalles de tu conexión
config = {
    'user': 'mariadb',
    'password': 'mariadb',
    'host': 'localhost',
    'port': 31226,
    'database': 'dev'
}

# Conéctate a la base de datos
conexion = mysql.connector.connect(**config)

if conexion.is_connected():
    print("Conexión exitosa")

    # Crea un cursor
    cursor = conexion.cursor()

    # Crear tabla
    crear_tabla = """
    CREATE TABLE IF NOT EXISTS personas (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nombre VARCHAR(100),
        edad INT
    )
    """
    cursor.execute(crear_tabla)
    print("Tabla creada")

    # Insertar datos
    datos = [
        ('Alice', 30),
        ('Bob', 25),
        ('Charlie', 35)
    ]
    insertar_datos = """
    INSERT INTO personas (nombre, edad)
    VALUES (%s, %s)
    """
    cursor.executemany(insertar_datos, datos)
    print(f"{cursor.rowcount} registros insertados")

    # Confirma los cambios
    conexion.commit()

    # Cierra el cursor y la conexión
    cursor.close()
    conexion.close()
    print("Conexión cerrada")
else:
    print("No se pudo conectar a la base de datos")
