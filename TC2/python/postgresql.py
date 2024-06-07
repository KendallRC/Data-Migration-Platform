import psycopg2

config = {
    'user': 'postgresql',
    'password': 'postgresql',
    'host': 'localhost',
    'port': 36201,  # El puerto predeterminado de PostgreSQL es 5432
    'database': 'dev'
}

# Intenta conectarte a la base de datos
try:
    cnx = psycopg2.connect(**config)

    # Si la conexión tiene éxito, creamos un cursor para ejecutar consultas SQL
    cursor = cnx.cursor()
    
    crear_tabla = """
    CREATE TABLE IF NOT EXISTS personas (
        id SERIAL PRIMARY KEY,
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
        ('Charlie', 35),
        ('David', 28),
        ('Eva', 32),
        ('Frank', 40),
        ('Grace', 27),
        ('Hannah', 33),
        ('Ian', 36),
        ('Jenny', 29),
        ('Kevin', 24),
        ('Laura', 31),
        ('Michael', 38),
        ('Nancy', 26),
        ('Oscar', 34),
        ('Pamela', 39),
        ('Quentin', 23),
        ('Rachel', 37),
        ('Steve', 22),
        ('Tina', 41)
    ]
        
    insertar_datos = """
    INSERT INTO personas (nombre, edad)
    VALUES (%s, %s)
    """
    cursor.executemany(insertar_datos, datos)
    print(f"{cursor.rowcount} registros insertados")

    # Confirma los cambios
    cnx.commit()

    # Cierra el cursor y la conexión
    cursor.close()
    cnx.close()
    print("Conexión cerrada")

except psycopg2.Error as e:
    print("Error al conectar a la base de datos:", e)
