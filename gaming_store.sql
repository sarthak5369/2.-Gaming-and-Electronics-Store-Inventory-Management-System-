-- gaming_store.sql
-- Run this script in MySQL Workbench to create the database, table and sample data.

CREATE DATABASE IF NOT EXISTS gaming_store;
USE gaming_store;

-- Start fresh each time this script is run
DROP TABLE IF EXISTS products;

CREATE TABLE products (
    product_id   INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category     VARCHAR(50)  NOT NULL,
    price        DECIMAL(10,2) NOT NULL,
    quantity     INT NOT NULL
);

INSERT INTO products (product_name, category, price, quantity) VALUES
('Gaming Mouse',        'Accessories', 1499.00, 40),
('Mechanical Keyboard', 'Accessories', 3299.00, 25),
('Gaming Laptop',       'Computers',   89999.00, 8),
('PlayStation 5',       'Consoles',    49999.00, 12),
('GTA 6',               'Games',       4999.00, 60),
('Gaming Controller',   'Accessories', 4499.00, 30),
('Headphones',          'Audio',       2999.00, 35),
('Monitor 24 inch',     'Displays',    11999.00, 15);

SELECT * FROM products;
