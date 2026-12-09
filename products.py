# products.py
# All product operations (CRUD) live here:
# Create (add), Read (view/search), Update, Delete

from mysql.connector import Error
from database import get_connection


# ---------- Small helper functions for safe input ----------

def get_text(message):
    """Keep asking until the user types something (not empty)."""
    while True:
        value = input(message).strip()
        if value != "":
            return value
        print("This field cannot be empty. Try again.")


def get_price(message):
    """Keep asking until the user types a valid positive price."""
    while True:
        try:
            value = float(input(message))
            if value > 0:
                return value
            print("Price must be greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a number (example: 1499.50).")


def get_quantity(message):
    """Keep asking until the user types a valid whole number (0 or more)."""
    while True:
        try:
            value = int(input(message))
            if value >= 0:
                return value
            print("Quantity cannot be negative.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def print_table(rows):
    """Print a list of products in a neat table."""
    print("\n" + "-" * 78)
    print(f"{'ID':<5}{'Name':<28}{'Category':<15}{'Price':>12}{'Qty':>8}")
    print("-" * 78)
    for row in rows:
        # row = (product_id, product_name, category, price, quantity)
        print(f"{row[0]:<5}{row[1]:<28}{row[2]:<15}{float(row[3]):>12.2f}{row[4]:>8}")
    print("-" * 78)


# ---------- 1. Add Product (CREATE) ----------

def add_product():
    print("\n--- Add New Product ---")
    name = get_text("Product name: ")
    category = get_text("Category: ")
    price = get_price("Price: ")
    quantity = get_quantity("Quantity: ")

    connection = get_connection()
    if connection is None:
        return
    try:
        cursor = connection.cursor()
        # %s are placeholders - MySQL fills them safely (prevents SQL injection)
        query = "INSERT INTO products (product_name, category, price, quantity) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (name, category, price, quantity))
        connection.commit()   # commit saves the change permanently
        print(f"Product added successfully! (ID: {cursor.lastrowid})")
    except Error as e:
        print("Database error:", e)
    finally:
        connection.close()


# ---------- 2. View All Products (READ) ----------

def view_products():
    print("\n--- All Products ---")
    connection = get_connection()
    if connection is None:
        return
    try:
        cursor = connection.cursor()
        cursor.execute("SELECT product_id, product_name, category, price, quantity FROM products")
        rows = cursor.fetchall()
        if len(rows) == 0:
            print("No products found.")
        else:
            print_table(rows)
    except Error as e:
        print("Database error:", e)
    finally:
        connection.close()


# ---------- 3. Search Product (READ) ----------

def search_product():
    print("\n--- Search Product ---")
    text = get_text("Enter product name or product ID: ")

    connection = get_connection()
    if connection is None:
        return
    try:
        cursor = connection.cursor()
        if text.isdigit():
            # User typed a number, so search by ID
            query = "SELECT product_id, product_name, category, price, quantity FROM products WHERE product_id = %s"
            cursor.execute(query, (int(text),))
        else:
            # User typed text, so search by name (partial match allowed)
            query = "SELECT product_id, product_name, category, price, quantity FROM products WHERE product_name LIKE %s"
            cursor.execute(query, ("%" + text + "%",))

        rows = cursor.fetchall()
        if len(rows) == 0:
            print("No matching product found.")
        else:
            print_table(rows)
    except Error as e:
        print("Database error:", e)
    finally:
        connection.close()


# ---------- 4. Update Product (UPDATE) ----------

def update_product():
    print("\n--- Update Product ---")
    try:
        product_id = int(input("Enter the product ID to update: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    connection = get_connection()
    if connection is None:
        return
    try:
        cursor = connection.cursor()

        # First, check that the product exists
        cursor.execute(
            "SELECT product_id, product_name, category, price, quantity FROM products WHERE product_id = %s",
            (product_id,)
        )
        product = cursor.fetchone()
        if product is None:
            print("No product found with that ID.")
            return

        print("Current details:")
        print_table([product])
        print("Press Enter to keep the current value.")

        # Ask for each field. If the user presses Enter, keep the old value.
        new_name = input(f"New name [{product[1]}]: ").strip()
        if new_name == "":
            new_name = product[1]

        new_category = input(f"New category [{product[2]}]: ").strip()
        if new_category == "":
            new_category = product[2]

        new_price = input(f"New price [{float(product[3]):.2f}]: ").strip()
        if new_price == "":
            new_price = product[3]
        else:
            try:
                new_price = float(new_price)
                if new_price <= 0:
                    print("Price must be greater than 0. Update cancelled.")
                    return
            except ValueError:
                print("Invalid price. Update cancelled.")
                return

        new_quantity = input(f"New quantity [{product[4]}]: ").strip()
        if new_quantity == "":
            new_quantity = product[4]
        else:
            try:
                new_quantity = int(new_quantity)
                if new_quantity < 0:
                    print("Quantity cannot be negative. Update cancelled.")
                    return
            except ValueError:
                print("Invalid quantity. Update cancelled.")
                return

        query = """UPDATE products
                   SET product_name = %s, category = %s, price = %s, quantity = %s
                   WHERE product_id = %s"""
        cursor.execute(query, (new_name, new_category, new_price, new_quantity, product_id))
        connection.commit()
        print("Product updated successfully!")
    except Error as e:
        print("Database error:", e)
    finally:
        connection.close()


# ---------- 5. Delete Product (DELETE) ----------

def delete_product():
    print("\n--- Delete Product ---")
    try:
        product_id = int(input("Enter the product ID to delete: "))
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return

    connection = get_connection()
    if connection is None:
        return
    try:
        cursor = connection.cursor()

        # Check that the product exists
        cursor.execute(
            "SELECT product_id, product_name, category, price, quantity FROM products WHERE product_id = %s",
            (product_id,)
        )
        product = cursor.fetchone()
        if product is None:
            print("No product found with that ID.")
            return

        print_table([product])
        confirm = input("Are you sure you want to delete this product? (y/n): ").strip().lower()
        if confirm != "y":
            print("Delete cancelled.")
            return

        cursor.execute("DELETE FROM products WHERE product_id = %s", (product_id,))
        connection.commit()
        print("Product deleted successfully!")
    except Error as e:
        print("Database error:", e)
    finally:
        connection.close()
