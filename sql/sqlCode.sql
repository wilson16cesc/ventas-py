--Creacion de la base de datos tienda.
CREATE DATABASE tienda;
USE tienda;
-- Se crea la tabla Clientes 
CREATE TABLE Clientes (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    ciudad VARCHAR(50),
    fecha_registro DATE
);
-- Se insertan Clientes a la base de datos
INSERT INTO Clientes (nombre, ciudad, fecha_registro) VALUES
('Juan Pérez', 'Bogotá', '2023-01-15'),
('María López', 'Medellín', '2023-02-20'),
('Carlos Gómez', 'Cali', '2023-03-05'),
('Ana Torres', 'Bogotá', '2023-03-25'),
('Luis Ramírez', 'Barranquilla', '2023-04-10');

CREATE TABLE Productos (
    id_producto INT AUTO_INCREMENT PRIMARY KEY,
    categoria VARCHAR(50),
    precio DECIMAL(10,2)
);

INSERT INTO Productos (categoria, precio) VALUES
('Electrónica', 500),
('Electrónica', 1500),
('Hogar', 200),
('Hogar', 750),
('Ropa', 100);

CREATE TABLE Ventas (
    id_venta INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT,
    id_producto INT,
    fecha_venta DATE,
    cantidad INT,
    FOREIGN KEY (id_cliente) REFERENCES Clientes(id_cliente),
    FOREIGN KEY (id_producto) REFERENCES Productos(id_producto)
);

INSERT INTO Ventas VALUES
(NULL,1,1,'2023-05-01',2),
(NULL,1,3,'2023-05-15',1),
(NULL,2,1,'2023-06-05',1),
(NULL,3,3,'2023-06-20',3),
(NULL,3,2,'2023-06-25',1),
(NULL,4,5,'2023-07-10',4),
(NULL,5,1,'2023-07-15',2),
(NULL,5,1,'2023-07-20',1);

