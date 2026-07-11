#Function to write updated product data back to the file
def write_products(filename, d):
    try:
        #Open the product details file in write mode
        with open(filename, "w") as file:
            for product in d.values():
                line = ",".join(product) #Joining the product attributes with commas
                file.write(line + "\n") #Write the product data to the file
    except Exception:
        print("Error writing to file.")
