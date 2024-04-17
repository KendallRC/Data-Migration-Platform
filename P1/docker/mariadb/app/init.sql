USE dev;

DROP TABLE IF EXISTS persona;

DROP TABLE IF EXISTS car;

CREATE TABLE persona (
    cedula TEXT,
    nombre TEXT,
    id INT PRIMARY KEY,
    provincia TEXT,
    canton TEXT
);

CREATE TABLE car (
    id INT PRIMARY KEY,
    owner INT NOT NULL,
    description TEXT,
    FOREIGN KEY (owner) REFERENCES persona(id)
);

INSERT INTO persona (cedula, nombre, id, provincia, canton)
VALUES
    (206150538, 'Nereo Campos', 1, 'Cartago', 'Cartago'),
    (369570589, 'Juan Perez', 2, 'Alajuela', 'Alajuela'),
    (123456789, 'Maria Rodriguez', 3, 'San Jose', 'San Jose'),
    (987654321, 'Luis Gonzalez', 4, 'Heredia', 'Heredia'),
    (555555555, 'Ana Martinez', 5, 'Limon', 'Limon'),
    (777777777, 'Pedro Gomez', 6, 'Guanacaste', 'Liberia'),
    (888888888, 'Laura Fernandez', 7, 'Puntarenas', 'Puntarenas'),
    (222222222, 'Carlos Diaz', 8, 'San Jose', 'Desamparados'),
    (333333333, 'Monica Herrera', 9, 'Cartago', 'Paraiso'),
    (444444444, 'Mario Sanchez', 10, 'Alajuela', 'San Ramon'),
    (999999999, 'Ejemplo Persona', 11, 'Puntarenas', 'Puntarenas'),
    (111111111, 'Elena Jimenez', 12, 'Heredia', 'Heredia'),
    (222233334, 'Jorge Rojas', 13, 'San Jose', 'Escazu'),
    (554433322, 'Carolina Castro', 14, 'Cartago', 'La Union'),
    (998877665, 'Gabriel Solis', 15, 'Puntarenas', 'Quepos'),
    (445566778, 'Marisol Arias', 16, 'Limon', 'Limon'),
    (112233445, 'Diego Aguilar', 17, 'Heredia', 'Heredia'),
    (665544332, 'Esteban Vargas', 18, 'Guanacaste', 'Liberia'),
    (223344556, 'Sofia Chaves', 19, 'Alajuela', 'San Ramon'),
    (990011223, 'Roberto Morales', 20, 'San Jose', 'San Pedro'),
    (334455667, 'Veronica Mora', 21, 'Heredia', 'Heredia'),
    (778899001, 'Andres Cruz', 22, 'Puntarenas', 'Quepos'),
    (112233445, 'Natalia Rojas', 23, 'San Jose', 'Escazu'),
    (667788990, 'Lucia Zamora', 24, 'Cartago', 'La Union'),
    (334455667, 'Fernando Mora', 25, 'Heredia', 'Heredia'),
    (998877665, 'Valeria Solis', 26, 'Limon', 'Limon'),
    (990011223, 'Juanita Morales', 27, 'San Jose', 'San Pedro'),
    (667788990, 'Manuel Zamora', 28, 'Alajuela', 'San Ramon'),
    (223344556, 'Sofia Chaves', 29, 'Heredia', 'Heredia'),
    (990011223, 'Roberto Morales', 30, 'San Jose', 'San Pedro');

INSERT INTO car (id, owner, description)
VALUES
    (1, 1, 'Toyota Corolla Cross BWC-166, Blanco Perlado'),
    (2, 2, 'Honda CRV HUJ-987, Dorado'),
    (3, 3, 'Ford Fiesta XYZ-123, Rojo'),
    (4, 4, 'Chevrolet Spark ABC-456, Azul'),
    (5, 5, 'Nissan Sentra QWE-321, Gris'),
    (6, 6, 'Hyundai Tucson ASD-654, Plateado'),
    (7, 7, 'Kia Rio ZXC-987, Negro'),
    (8, 8, 'Mazda CX-5 POI-852, Azul Oscuro'),
    (9, 9, 'Volkswagen Gol KJH-369, Blanco'),
    (10, 10, 'Toyota Yaris LKJ-789, Rojo'),
    (11, 11, 'Ejemplo Descripción'),
    (12, 12, 'Honda Civic TYU-456, Plateado'),
    (13, 13, 'Chevrolet Aveo MNB-741, Gris Oscuro'),
    (14, 14, 'Toyota Hilux OLI-753, Verde'),
    (15, 15, 'Ford Ranger QWE-159, Negro'),
    (16, 16, 'Hyundai Accent UYT-357, Azul Claro'),
    (17, 17, 'Mitsubishi Montero LOP-852, Gris'),
    (18, 18, 'Mazda 3 JKL-951, Rojo'),
    (19, 19, 'Hyundai Elantra PLM-258, Plateado'),
    (20, 20, 'Toyota Camry VBN-357, Azul'),
    (21, 21, 'Honda Accord WER-369, Negro'),
    (22, 22, 'Nissan Altima UIO-741, Blanco'),
    (23, 23, 'Kia Sportage FDS-852, Dorado'),
    (24, 24, 'Chevrolet Malibu QAZ-963, Gris'),
    (25, 25, 'Toyota Rav4 POL-147, Verde'),
    (26, 26, 'Ford Escape KLP-258, Azul Oscuro'),
    (27, 27, 'Honda CRV DFG-369, Rojo'),
    (28, 28, 'Jeep Cherokee RTY-987, Negro'),
    (29, 29, 'Toyota Yaris LKJ-789, Rojo'),
    (30, 30, 'Jeep Renegade KLM-987, Plateado');
