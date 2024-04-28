import random
import string
import pymysql
from faker import Faker

fake = Faker()

# Configuración de MySQL
mysql_host = 'localhost'
mysql_user = 'IC4302'
mysql_password = 'dev'
mysql_database = 'dev'
mysql_port = 30002

provincias = ["San José", "Alajuela", "Cartago", "Heredia", "Guanacaste", "Puntarenas", "Limón"]
cantones = ["Escazú", "Alajuela", "Cartago", "Heredia", "Liberia", "Puntarenas", "Limón"]
datos_persona = set()  # Usamos un conjunto para evitar duplicados
datos_carro = []  # Lista para almacenar datos de carros

def generate_car_description():
    fabricantes = ["Toyota", "Honda", "Nissan", "Ford", "Chevrolet", "Volkswagen", "BMW", "Mercedes-Benz", "Audi", "Mazda"]
    modelos_toyota = ["Corolla", "Camry", "RAV4", "Yaris", "Prius"]
    modelos_honda = ["Civic", "Accord", "CR-V", "Pilot", "Odyssey"]
    modelos_nissan = ["Altima", "Sentra", "Rogue", "Pathfinder", "Titan"]
    modelos_ford = ["F-150", "Escape", "Explorer", "Focus", "Mustang"]
    modelos_chevrolet = ["Silverado", "Equinox", "Malibu", "Traverse", "Tahoe"]
    modelos_volkswagen = ["Jetta", "Tiguan", "Passat", "Golf", "Atlas"]
    modelos_bmw = ["3 Series", "5 Series", "X3", "X5", "M5"]
    modelos_mercedes = ["C-Class", "E-Class", "S-Class", "GLC", "GLE"]
    modelos_audi = ["A4", "A6", "Q5", "Q7", "TT"]
    modelos_mazda = ["Mazda3", "Mazda6", "CX-5", "CX-9", "MX-5 Miata"]

    fabricante = random.choice(fabricantes)
    if fabricante == "Toyota":
        modelo = random.choice(modelos_toyota)
    elif fabricante == "Honda":
        modelo = random.choice(modelos_honda)
    elif fabricante == "Nissan":
        modelo = random.choice(modelos_nissan)
    elif fabricante == "Ford":
        modelo = random.choice(modelos_ford)
    elif fabricante == "Chevrolet":
        modelo = random.choice(modelos_chevrolet)
    elif fabricante == "Volkswagen":
        modelo = random.choice(modelos_volkswagen)
    elif fabricante == "BMW":
        modelo = random.choice(modelos_bmw)
    elif fabricante == "Mercedes-Benz":
        modelo = random.choice(modelos_mercedes)
    elif fabricante == "Audi":
        modelo = random.choice(modelos_audi)
    elif fabricante == "Mazda":
        modelo = random.choice(modelos_mazda)
    else:
        modelo = "Modelo Desconocido"

    placa = ''.join(random.choices(string.ascii_uppercase, k=3)) + '-' + ''.join(random.choices(string.digits, k=3))
    color = fake.color_name()
    descripcion = f"{fabricante} {modelo} {placa}, {color}"  # Formato específico de descripción
    return descripcion

while len(datos_persona) < 100:  # Cambia el número según la cantidad de datos que desees generar
    cedula = fake.unique.random_int(min=100000000, max=999999999)
    nombre = fake.first_name()
    id_persona = fake.unique.random_int(min=1, max=1000)
    provincia = random.choice(provincias)
    datos_persona.add((cedula, nombre, id_persona, provincia,  provincia))

    # Generar datos para carros
    id_carro = fake.unique.random_int(min=1, max=1000)
    owner = str(id_persona)  # Establecer el owner como el id de la persona
    descripcion = generate_car_description()
    datos_carro.append((id_carro, owner, descripcion))

def insertar_datos_mariadb(datos_persona, datos_carro):
    try:
        connection = pymysql.connect(
            host=mysql_host,
            user=mysql_user,
            password=mysql_password,
            database=mysql_database,
            port=mysql_port
        )

        with connection.cursor() as cursor:
            # Crear el query de inserción para persona
            sql_persona = "INSERT INTO persona (cedula, nombre, id, provincia, Canton) VALUES (%s, %s, %s, %s, %s)"
            # Crear el query de inserción para carro
            sql_carro = "INSERT INTO car (id, owner, description) VALUES (%s, %s, %s)"

            # Insertar datos de persona
            for dato in datos_persona:
                cursor.execute(sql_persona, dato)
            
            # Insertar datos de carro
            for carro in datos_carro:
                cursor.execute(sql_carro, carro)

            connection.commit()
            connection.close()

            print("Datos insertados correctamente.")
    except Exception as e:
        print("Error al insertar datos en MariaDB:", e)

insertar_datos_mariadb(datos_persona, datos_carro)
