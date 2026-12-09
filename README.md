
Gaming & Electronics Store - Inventory Management System

A simple command-line application built with Python and MySQL to manage products in a gaming and electronics store. It performs complete CRUD operations (Create, Read, Update, Delete) on a MySQL database.

Features
Add Product - add a new product with name, category, price and quantity
View All Products - display all products in a clean table
Search Product - search by product name (partial match) or product ID
Update Product - update name, category, price or quantity (press Enter to keep the current value)
Delete Product - delete a product, with a confirmation prompt
Exit
Tech Stack
Python 3
MySQL
MySQL Workbench
mysql-connector-python
VS Code
Project Structure
GamingStore/
├── main.py            # Menu and program flow
├── database.py        # MySQL connection
├── products.py        # CRUD operations
├── gaming_store.sql   # Creates database, table and sample data
└── README.md
Database Design

Database: gaming_store, Table: products

Column	Type	Description
product_id	INT, Primary Key, Auto Increment	Unique product ID
product_name	VARCHAR(100)	Name of the product
category	VARCHAR(50)	Product category
price	DECIMAL(10,2)	Product price
quantity	INT	Available stock
How to Run
Install Python (3.8 or higher) and MySQL Server with MySQL Workbench.
Install the connector:
pip install mysql-connector-python
Create the database: open gaming_store.sql in MySQL Workbench and click the Execute (lightning bolt) button. This creates the database, the table and 8 sample products.
Set your MySQL password: open database.py and change the password to your own MySQL password:
python
password="your_password_here"

Do not upload your real password to GitHub.

Run the project:
python main.py
Sample Output
===== Gaming & Electronics Store =====
1. Add Product
2. View All Products
3. Search Product
4. Update Product
5. Delete Product
6. Exit

Enter your choice: 2

------------------------------------------------------------------------------
ID   Name                        Category             Price     Qty
------------------------------------------------------------------------------
1    Gaming Mouse                Accessories        1499.00      40
2    Mechanical Keyboard         Accessories        3299.00      25
4    PlayStation 5               Consoles          49999.00      12
------------------------------------------------------------------------------
Key Concepts Used
Connecting Python to MySQL using mysql-connector-python
CRUD operations with SQL queries
Parameterized queries (%s placeholders) to prevent SQL injection
Input validation and error handling (try / except / finally)
Modular code split across multiple files
Possible Future Improvements
Low-stock alerts
Export products to a CSV file
Sort products by price or quantity

Sarthak Negi
