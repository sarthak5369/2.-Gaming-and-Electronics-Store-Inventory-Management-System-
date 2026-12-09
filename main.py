# main.py
# This is the file you run. It shows the menu and calls the right function.

from products import (
    add_product,
    view_products,
    search_product,
    update_product,
    delete_product,
)


def show_menu():
    print("\n===== Gaming & Electronics Store =====")
    print("1. Add Product")
    print("2. View All Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Exit")


def main():
    while True:
        show_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            view_products()
        elif choice == "3":
            search_product()
        elif choice == "4":
            update_product()
        elif choice == "5":
            delete_product()
        elif choice == "6":
            print("Thank you for using the Inventory System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


# This line means: run main() only when this file is run directly
if __name__ == "__main__":
    main()
