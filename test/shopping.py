def product_inventory():
    inventory = {}
    n = int(input("Enter the number of products to add:"))
    
    for i in range(1,n+1):
        print("-"*20)
        print(f"Enter the {i}st/nd/rd/th product details:")
        product_id = int(input("Enter the Product ID:"))
        product_name = input("Enter the Product Name:")
        category = input("Enter the Category of product:")
        price = int(input("Enter the price of the product:"))
        stock = int(input("Enter the available stock:"))
        
        inventory[product_id] = {
            "Product Name":product_name,
            "Category" : category,
            "Price" : price,
            "Stock" : stock
        }
        
    print("Product Inventory")
    return inventory

inv = product_inventory()
print(inv)   

def customer():
    print("-"*20)  
    print("Customer Details:")
    customer_id = int(input("Enter Customer ID:"))
    customer_name = input("Enter Customer Name:")
    products = {}
    n = int(input("Enter the number of products purchased:"))
    
    for i in range(1,n+1):
        print("*"*20)
        print(f"Product{i}:")
        print(f"Product ID:")
        
