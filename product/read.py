#Read product details from file into dictionary

def read_products(filename):
    d = {} #Dictionary to store product details
    try:
        #Open the product details file in read mode
        with open("productdetail.txt", "r") as file:
            data = file.readlines() # Read all lines from the fule
            p_id = 1 #Starting the product ID from 1
            for line in data:
                line = line.replace("\n", "").split(",")  # Remove newline and split data
                d[p_id] = line #Store each product with a different ID
                p_id += 1 #Increase product ID
    except FileNotFoundError:
        print("Product file not found!") #Errror handling if file is missing
    return d # Return to the dictionary with product data
        
    
