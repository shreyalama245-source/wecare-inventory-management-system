from datetime import datetime

# Function to display products
def display_products(d):
    print("<>" * 65)
    print("S.N.\tProduct Name\tBrand Name\tQuantity Price\tCountry")
    print("-" * 130)
    for key, value in d.items():
        print(key, end="\t")
        for i in range(len(value)):
            if i == 3:
                print(int(d[key][3]) * 2, end="\t")  # Selling price (double of cost price)
            else:
                print(value[i], end="\t")
        print()
    print("<>" * 65)

#Function to validate customer name in alphabets
def validName(name):
    return name != "" and all((c >= 'A' and c <= 'Z') or (c >= 'a' and c <= 'z' )for c in name)

#Function to validate phone number of 10 digits
def validPhone(phone):
    return len(phone) == 10 and phone.isdigit()

#Function to generate and print invoice for a sale and purchase
def generate_invoice(name, phone_number, purchased_items, total, free_items, transaction_type):
    now = datetime.now()
    timestamp = str(now.year) + str(now.month).zfill(2) + str(now.day).zfill(2) + "_" + str(now.hour).zfill(2) + str(now.minute).zfill(2) + str(now.second).zfill(2)
    filename = transaction_type + "_invoice_" + timestamp + ".txt"

    header = "--------------------------------------------------------------\n"
    title = "                           INVOICE                            \n"
    separator = "--------------------------------------------------------------\n"
    store_info = "\t \t WeCare Wholesale\nKamalpokhari, Kathmandu | Phone No: 9814567810, 9865740312\n"
    date_time = ("Date:" + str(now.year) + "-" + str(now.month)+"-"+str(now.day)+ "\tTime:" + str(now.hour) + ":"+ str(now.minute) + ":" + str(now.second) + "\n")
    customer_info = "Customer Name: " + name + "\nPhone Number: " + phone_number + "\n\n"
    
    items_header = "Items Purchased:\n" + separator
    columns = "S.N.   Product Name        Brand Name      Quantity    Price  \n" + separator

    items_list = "\n".join(["{:<6} {:<15} {:<15} {:<6} {:<6}".format(i+1, item[0], item[1], item[2], item[3]) for i, item in enumerate(purchased_items)])

    total_info = separator + "Free Items: " + str(free_items) + " (Buy 3 Get 1 Free Offer)\n"
    grand_total = "Total Amount: NPR " + str(total) + "\n" + separator
    thanks_message = "Thank you for shopping with us!\n" + separator

    invoice = "\n".join([header, title, separator, store_info, date_time, customer_info, items_header, columns, items_list, total_info, grand_total, thanks_message])

    print(invoice)

    #Save the invoice to a text file
    try:
        with open(filename, "w") as file:
            file.write(invoice) #Write invoice content to file
    except Exception:
        print("Error while saving invoice.")

#Function to handle the process of selling products
def sell_products(d):
    while True:
        name = input("Enter Customer Name: ")
        if validName(name):
            break
        print("Invalid name! Please enter alphabetical letters only.")

    while True:
        phone = input("Enter Customer's Phone Number: ")
        if validPhone(phone):
            break
        print("Invalid phone number! Must be 10 digits.")

    purchased_items = []
    total = 0
    free_items_total = 0

    while True:
        product_id = input("Enter product ID to sell or type 'exit' to stop: ")
        if product_id.lower() == "exit":
            break
        if not product_id.isdigit() or int(product_id) not in d:
            print("Invalid products ID.")
            continue
        try:
            product_id = int(product_id)
            product_quantity = int(input("Enter the product quantity: "))
        except ValueError:
            print("Invalid input! Please enter valid numbers.")
            continue
            
        if product_id not in d:
            print("Invalid product ID! Please try again.")
            continue
                        
        free_items = product_quantity // 3  # Buy 3 Get 1 Free
        total_quantity = product_quantity + free_items
            
        if total_quantity > int(d[product_id][2]):
            print("Insufficient stock! Please enter a lower quantity.")
            continue
            
        d[product_id][2] = str(int(d[product_id][2]) - total_quantity)#Update stock after sale
        price = int(d[product_id][3]) * 2  #Calculating Selling price
        total += price * product_quantity
        purchased_items.append([d[product_id][0], d[product_id][1], product_quantity, price])
        
    if purchased_items:
        generate_invoice(name, phone, purchased_items, total, free_items, "sale")
            
#Function to handle the restocking products
def restock_products(d):
    try:
        product_id = int(input("Enter product ID to restock: "))
        quantity = int(input("Enter the quantity to add: "))
        if product_id in d:
            d[product_id][2] = str(int(d[product_id][2]) + quantity)  # Increase inventory
            print("Successfully updated the restocking products.")
        else:
            print("\nInvalid product ID. Please check and try again.")
        
            write.write_products("productdetail.txt", data)
    except ValueError:
        print("Please enter valid numbers.")
        
