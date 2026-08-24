project_topic = "Shopping Bill Generator Program"
print(project_topic.center(50))



def Shopping():
    Items = {
            "Men's Collection" : 
                {"T-shirt" : 250,
                "Shirt" : 350,
                "Jeans": 550,
                "Lower": 300},

            "Women's Collection":
                {"Tops": 350,
                "Women's t-shiJeans" : 565,
                "Suit Set": 550,
                "Pants":460,
                "Women's Shoes": 535},

            "Kid's Collection":
                {"Coord Set": 350,
                "Boys's T-shirt": 180,
                "Girl's Frock": 220,
                "Girl's Tops" : 250},

            "Household Items":
                {"Cooker":450,
                "Dustbin": 300,
                "3 Set Of Cups": 250,
                "1 Dozon Spoon": 400,
                "5 Set Of Glass": 400},

            "Grocery Items":
                {"Namkeen":140,
                "Milk": 75,
                "Bread": 82,
                "Butter": 120,
                "1 Dozon Of Eggs": 85 }
                                        }

    cart={}
    while True:
        front_page = "MENUE BAR"
        print(front_page.center(50))
        print(" 1. Show Items ")
        print(" 2. Add Item in Cart ")
        print(" 3. total ")
        print(" 4. Apply Discount ")
        print(" 5. Exit ")

        choice = int(input("Enter choice in number : "))

        if choice==1:
            print("---Available Items---")
            print(Items )
            input("\nPress Enter to return to menu : ") 


        elif choice == 2:
            while True:
                add = input("Enter Item which you want to buy : ").title()
                if add=="Exit":
                    break

                found = False
                for category,items in Items.items():
                    if add in items:
                        print(f"Your listed Item with price = {add} : {items[add]}")
                        cart[add]=items[add]
                        found = True
                        break
                    
                if add not in items:
                    print(f"{add} is not in the Shop")

        elif choice == 3:
            total=sum(cart.values())
            print("Your Total amount : ",total)

        elif choice==4:
            total=sum(cart.values())
            if total>500:
                after_discount = total-100
                print("After Discount, Yout Total Amount :",after_discount)
            else:
                print(f"Your total Amount ; {total}")

        elif choice==5:
            print("Thanku for Shopping")
            break

        else:
            print("Invalid choice! Please Try again.")

                
Shopping()