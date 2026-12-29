CREATE DATABASE enterprise_db;

USE enterprise_db;

SHOW DATABASES;

SELECT DATABASE();

CREATE TABLE departments (
    department_id INT PRIMARY KEY AUTO_INCREMENT,
    department_name VARCHAR(50) NOT NULL UNIQUE,
    location VARCHAR(50),
    budget DECIMAL(12,2)
);

INSERT INTO departments
(department_name, location, budget)
VALUES
('IT', 'Pune', 500000),
('HR', 'Mumbai', 200000),
('Finance', 'Nashik', 300000),
('Marketing', 'Pune', 250000),
('Sales', 'Hyderabad', 400000);


CREATE TABLE employees (
    employee_id INT PRIMARY KEY AUTO_INCREMENT,
    employee_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    gender VARCHAR(10),
    salary DECIMAL(10,2),
    joining_date DATE,
    department_id INT,

    FOREIGN KEY (department_id)
    REFERENCES departments(department_id)
);

INSERT INTO employees
(employee_name, email, gender, salary, joining_date, department_id)
VALUES
('Aarav Sharma', 'aarav@technova.com', 'Male', 55000, '2024-01-15', 1),
('Priya Patil', 'priya@technova.com', 'Female', 48000, '2023-06-10', 2),
('Rohan Deshmukh', 'rohan@technova.com', 'Male', 65000, '2022-03-20', 1),
('Sneha Joshi', 'sneha@technova.com', 'Female', 52000, '2024-08-12', 3),
('Aditya Kulkarni', 'aditya@technova.com', 'Male', 45000, '2023-11-05', 4),
('Pooja More', 'pooja@technova.com', 'Female', 60000, '2022-07-18', 5),
('Karan Shah', 'karan@technova.com', 'Male', 70000, '2021-04-25', 1),
('Neha Pawar', 'neha@technova.com', 'Female', 42000, '2025-01-10', 2),
('Rahul Jadhav', 'rahul@technova.com', 'Male', 58000, '2023-09-15', 5),
('Ananya Rao', 'ananya@technova.com', 'Female', 62000, '2022-12-01', 3);


CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(15),
    city VARCHAR(50),
    registration_date DATE
);

INSERT INTO customers
(customer_name, email, phone, city, registration_date)
VALUES
('Amit Verma', 'amit@gmail.com', '9876543210', 'Pune', '2024-01-10'),
('Snehal Patil', 'snehal@gmail.com', '9876543211', 'Mumbai', '2024-02-15'),
('Raj Mehta', 'raj@gmail.com', '9876543212', 'Nashik', '2024-03-20'),
('Kavya Shah', 'kavya@gmail.com', '9876543213', 'Hyderabad', '2024-04-12'),
('Omkar Joshi', 'omkar@gmail.com', '9876543214', 'Pune', '2024-05-18'),
('Riya Desai', 'riya@gmail.com', '9876543215', 'Nagpur', '2024-06-25'),
('Sahil Kulkarni', 'sahil@gmail.com', '9876543216', 'Mumbai', '2024-07-05'),
('Isha Rao', 'isha@gmail.com', '9876543217', 'Pune', '2024-08-14');

CREATE TABLE products (
    product_id INT PRIMARY KEY AUTO_INCREMENT,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    price DECIMAL(10,2) NOT NULL,
    stock_quantity INT DEFAULT 0
);

INSERT INTO products
(product_name, category, price, stock_quantity)
VALUES
('Laptop', 'Electronics', 65000, 25),
('Keyboard', 'Accessories', 1500, 100),
('Mouse', 'Accessories', 800, 150),
('Monitor', 'Electronics', 12000, 40),
('Printer', 'Electronics', 18000, 15),
('Headphones', 'Accessories', 2500, 75),
('Webcam', 'Accessories', 3500, 30),
('Tablet', 'Electronics', 30000, 20);

CREATE TABLE orders (
    order_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT NOT NULL,
    order_date DATE NOT NULL,
    order_status VARCHAR(20) DEFAULT 'Pending',
    total_amount DECIMAL(12,2),

    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id)
);

INSERT INTO orders
(customer_id, order_date, order_status, total_amount)
VALUES
(1, '2025-01-05', 'Delivered', 66500),
(2, '2025-01-08', 'Pending', 1500),
(3, '2025-01-10', 'Delivered', 24800),
(4, '2025-01-12', 'Shipped', 30000),
(5, '2025-01-15', 'Cancelled', 12000),
(1, '2025-01-18', 'Delivered', 2500),
(6, '2025-01-20', 'Pending', 18000),
(7, '2025-01-22', 'Shipped', 38500),
(8, '2025-01-25', 'Delivered', 65000),
(3, '2025-01-28', 'Pending', 3500);

CREATE TABLE order_items (
    item_id INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL,
    item_price DECIMAL(10,2) NOT NULL,

    FOREIGN KEY (order_id)
    REFERENCES orders(order_id),

    FOREIGN KEY (product_id)
    REFERENCES products(product_id)
);

INSERT INTO order_items
(order_id, product_id, quantity, item_price)
VALUES
(1, 1, 1, 65000),
(1, 2, 1, 1500),
(2, 2, 1, 1500),
(3, 4, 2, 12000),
(3, 3, 1, 800),
(4, 8, 1, 30000),
(5, 4, 1, 12000),
(6, 6, 1, 2500),
(7, 5, 1, 18000),
(8, 1, 0, 65000),
(8, 6, 1, 2500),
(8, 7, 1, 3500),
(9, 1, 1, 65000),
(10, 7, 1, 3500);

UPDATE order_items
SET quantity = 1
WHERE order_id = 8 AND product_id = 1;


CREATE TABLE audit_logs (
    log_id INT PRIMARY KEY AUTO_INCREMENT,
    table_name VARCHAR(50) NOT NULL,
    operation_type VARCHAR(20) NOT NULL,
    record_id INT,
    performed_by VARCHAR(100),
    operation_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    description VARCHAR(255)
);

INSERT INTO audit_logs
(table_name, operation_type, record_id, performed_by, description)
VALUES
('employees', 'INSERT', 1, 'admin', 'New employee added'),
('employees', 'UPDATE', 2, 'admin', 'Employee salary updated'),
('customers', 'INSERT', 1, 'admin', 'New customer registered'),
('orders', 'INSERT', 1, 'sales_user', 'New customer order created'),
('products', 'UPDATE', 3, 'inventory_user', 'Product stock updated');

show tables;

SELECT 'departments' AS table_name, COUNT(*) AS total FROM departments
UNION ALL
SELECT 'employees', COUNT(*) FROM employees
UNION ALL
SELECT 'customers', COUNT(*) FROM customers
UNION ALL
SELECT 'products', COUNT(*) FROM products
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL
SELECT 'audit_logs', COUNT(*) FROM audit_logs;


-- phase 2

INSERT INTO employees
(employee_name, email, gender, salary, joining_date, department_id)
VALUES
('Varun Patil', 'varun@technova.com', 'Male', 55000, '2025-02-10', 1);

UPDATE employees
SET salary = 60000
WHERE employee_id = 1;

UPDATE employees
SET salary = salary * 1.10
WHERE department_id = 1;

SELECT COUNT(*) AS total_employees
FROM employees;

SELECT
MAX(salary) AS highest_salary,
MIN(salary) AS lowest_salary
FROM employees;

SELECT department_id, COUNT(*) AS total_employees
FROM employees
GROUP BY department_id;

SELECT
e.employee_name,
d.department_name
FROM employees e
INNER JOIN departments d
ON e.department_id = d.department_id;

SELECT
c.customer_name,
o.order_id,
o.order_date,
o.order_status
FROM customers c
INNER JOIN orders o
ON c.customer_id = o.customer_id;

SELECT
c.customer_name,
o.order_id,
p.product_name,
oi.quantity,
oi.item_price
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_items oi
ON o.order_id = oi.order_id
JOIN products p
ON oi.product_id = p.product_id;


-- phase 3
CREATE USER 'admin_user'@'localhost'
IDENTIFIED BY 'Admin@123';

GRANT ALL PRIVILEGES
ON enterprise_db.*
TO 'admin_user'@'localhost';

CREATE USER 'hr_user'@'localhost'
IDENTIFIED BY 'HR@123';

GRANT SELECT, INSERT, UPDATE
ON enterprise_db.employees
TO 'hr_user'@'localhost';

GRANT SELECT
ON enterprise_db.departments
TO 'hr_user'@'localhost';

CREATE USER 'report_user'@'localhost'
IDENTIFIED BY 'Report@123';

GRANT SELECT
ON enterprise_db.*
TO 'report_user'@'localhost';

SHOW GRANTS FOR 'admin_user'@'localhost';

SHOW GRANTS FOR 'hr_user'@'localhost';

SHOW GRANTS FOR 'report_user'@'localhost';

SELECT USER();

SELECT CURRENT_USER();