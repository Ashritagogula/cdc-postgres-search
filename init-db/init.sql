-- Create categories table
CREATE TABLE categories (
    category_id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL
);

-- Create products table
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    price NUMERIC(10,2) NOT NULL,
    category_id INT REFERENCES categories(category_id)
);

-- Required for CDC updates and deletes
ALTER TABLE products REPLICA IDENTITY FULL;

-- Create inventory table
CREATE TABLE inventory (
    inventory_id SERIAL PRIMARY KEY,
    product_id INT UNIQUE REFERENCES products(product_id),
    quantity INT NOT NULL CHECK (quantity >= 0)
);

ALTER TABLE inventory REPLICA IDENTITY FULL;

-- Create publication for CDC
CREATE PUBLICATION my_publication FOR ALL TABLES;