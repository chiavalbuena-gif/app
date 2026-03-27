USE tienda;

-- Borramos la tabla vieja que no tiene 'stock'
DROP TABLE IF EXISTS productos;

-- Creamos la tabla nueva con todas las columnas
CREATE TABLE productos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10, 2) NOT NULL,
    stock INT DEFAULT 0
);

-- Verificamos que se creó bien
DESCRIBE productos;