import read
import write
import operations

filename = "productdetail.txt"

#Main function to run the program
def main():
    print("\n")
    print("\t \t \t \t \t \tWeCare Wholesale")
    print("\n")
    print("\t \t \tKamalpokhari, Kathmandu | Phone No: 9814567810, 9865740312")
    print("\n")
    print("----------------------------------------------------------------------------------------------------------------------------------")
    print("\t \t \tWelcome to the system Admin! I hope you have a good day ahead.")
    print("----------------------------------------------------------------------------------------------------------------------------------")
    print("\n")

    #Read product data from file
    data = read.read_products("productdetail.txt")

    while True:
        print("\nAvailable Products\n")
        operations.display_products(data)
        print("-------------------------------------------------------------------------------------------------------------------------------")
        print("Given below are some of the options for you to carry out the needed operations in the system.")
        print("-------------------------------------------------------------------------------------------------------------------------------\n")
        print("Press 1 to Sell the product to a customer.")
        print("Press 2 to Purchase from the manufacturer.")
        print("Press 3 to Exit from the system.")
        print("\n-------------------------------------------------------------------------------------------------------------------------------\n")

        try:
            options = int(input("Choose and enter the option to continue: "))
        except ValueError:
            print("\nInvalid input! Please enter a number.")
            continue

    # Option 1: Selling the product
        if options == 1:
          operations.sell_products(data)
        
    # Option 2: Restocking the products
        elif options == 2:
            operations.restock_products(data)
        
    # Option 3: Exiting the system
        elif options == 3:
            print("Thank you for using the system, have a good day Admin!\n")
            break

    # Handling wrong input
        else:
            print("Invalid option!\n")
        write.write_products("productdetail.txt", data)
#Run the main function 
if __name__ == "__main__":
    main()
