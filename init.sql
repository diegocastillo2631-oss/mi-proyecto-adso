CREATE DATABASE IF NOT EXISTS mi_basedatos;

USE mi_basedatos;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(150) NOT NULL
);

INSERT INTO usuarios (nombre, correo)
VALUES
('Diego', 'diego@ejemplo.com'),
('Usuario de prueba', 'usuario@ejemplo.com');
