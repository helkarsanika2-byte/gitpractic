# Grocery Management System

# Create Dictionary
product = {
    "1.pro": "Milk",
    "2.pro": "Rice",
    "3.pro": "Eggs"
}
price = {
    "1.pro": 25.0,
    "2.pro": 50.0
}

# Display Menu
while True:

    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Display Products")
    print("5. Delete Product")
    print("6. update product")
    print("7. count product")
    print("8. prices")
    print("9. Exit")

    # Enter Choice
    choice = int(input("Enter your choice: "))

    # Add Product
    if choice == 1:
        n = int(input("How Many Products:"))
        for i in range(n):
            product_name = input("Enter product name: ")
            
            if product_name not in product.values():
                product[str(len(product) + 1) + ".pro"] = product_name
                print("Product added successfully")
                
            else:
                print("Product already Available")


    # View Products
    elif choice == 2:
        print(product)

    # Search Product
    elif choice == 3:
        search_product = input("Enter product name: ")

        if search_product in product.values():
            print("Product found")
        else:
            print("Product not found")

    # Display Products
    elif choice == 4:
        print("All Products:", product)

    # Delete Product
    elif choice == 5:
        print(product)
        delete_product = input("Enter product name to delete: ")

        if delete_product in product.values():
            product_key = next(
                key for key, value in product.items()
                if value == delete_product
            )
            del product[product_key]
            print("Product deleted successfully")
        else:
            print("Product not found")

    elif choice == 6:
        update_product = input("Enter product name to update: ")
        new_product_name = input("Enter your new product name: ")
        if update_product in product.values():
            product_key = next(
                key for key, value in product.items()
                if value == update_product  
                )
            product[product_key] = new_product_name
            print("Product updated successfully")
        else:
            print("Product not found")

    elif choice == 7:
        total = len(product)  
        print("Total number of products:", total) 

    elif choice == 8:
        print("price of products:",price) 
    



    elif choice == 9:
        print("Exiting the program...")
        break 