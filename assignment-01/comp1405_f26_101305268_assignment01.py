#Student Name: Diya Hiren Shah
#Student Number: 101305628

# this imports the base module library file generated for me
import portfolio_game_base_module_for_101305628 as game

# this is my main function definition..
def main():
    
    # Open the game window
    game.open_surf("BTS Arirang", 720, 540) 

    # Fill the background with the assigned colour: Sea
    game.fill_surf(18, 83, 89)

    # Display the game title at vertical position 210
    game.draw_text(210, "BTS Arirang", (255, 255, 255))

    # Draw the main rectangular around the game title
    #game.draw_rect((165, 180, 385, 100), (255, 255, 255), 3) # This was initially used but later changed to drawing lines
    game.draw_line((171, 180), (544, 180), (255, 255, 255), 3)  # Top
    game.draw_line((171, 280), (544, 280), (255, 255, 255), 3)  # Bottom
    game.draw_line((165, 185), (165, 275), (255, 255, 255), 3)  # Left
    game.draw_line((550, 185), (550, 275), (255, 255, 255), 3)  # Right
    

    # Border Accents around the rectangle

    # Top-left corner
    game.draw_line((171, 174), (171, 186), (255, 255, 255), 3)
    game.draw_line((159, 186), (171, 186), (255, 255, 255), 3)

    # Smaller L
    game.draw_line((164, 172), (164, 179), (255, 255, 255), 3)
    game.draw_line((164, 179), (157, 179), (255, 255, 255), 3)


    # Top-right corner
    game.draw_line((544, 174), (544, 186), (255, 255, 255), 3)
    game.draw_line((544, 186), (556, 186), (255, 255, 255), 3)

    # Smaller L
    game.draw_line((551, 172), (551, 179), (255, 255, 255), 3)
    game.draw_line((551, 179), (558, 179), (255, 255, 255), 3)


    # Bottom-left corner
    game.draw_line((171, 274), (171, 286), (255, 255, 255), 3)
    game.draw_line((159, 274), (171, 274), (255, 255, 255), 3)

    # Smaller L
    game.draw_line((164, 281), (164, 288), (255, 255, 255), 3)
    game.draw_line((164, 281), (157, 281), (255, 255, 255), 3)


    # Bottom-right corner
    game.draw_line((544, 274), (544, 286), (255, 255, 255), 3)
    game.draw_line((544, 274), (556, 274), (255, 255, 255), 3)

    # Smaller L
    game.draw_line((551, 281), (551, 288), (255, 255, 255), 3)
    game.draw_line((551, 281), (558, 281), (255, 255, 255), 3)

    # Keep the window open for 3 seconds
    game.hold_surf(300)


    print("Welcome to BTS Arirang World Tour")
    print("In this game we will understand how artists on tours "
          "manage their expenses and how will they make their choices to survive"
          "in the game.")
    leader = input(f"What is the first name of BTS leader?")
    print("What are the first names of the other members in your team")
    print("1.", leader)
    member2 = input("2. ")
    member3 = input("3. ")
    member4 = input("4. ")
    member5 = input("5. ")
    member6 = input("6. ")
    member7 = input("7. ")

    start_money = 101305628
    print(f"You start the tour with ${start_money:.2f} for all expenses")

    # Hair and Makeup
    print("\nHair and Makeup") #name
    print("Unit cost: $20 per product") #unit cost
    print("Hair and makeup products help artists prepare for concerts.") 

    hair_makeup = int(input("How many products would you like to buy?"))
                      
    # Calculate the total hair and makeup cost using the number of products purchased
    hair_makeup_cost = hair_makeup * 20
    #Total money substracted from the 1. cost
    bill = start_money - hair_makeup_cost 

    print(f"Bill so far: ${bill:.2f}")

    # Fuel
    print("\nFuel") 
    print("Unit cost: $2 per litre") 
    print("Fuel is required to travel between cities and concert venues.")

    fuel = int(input("How many litres would you like to buy? "))
    fuel_cost = fuel * 2
    bill = bill - fuel_cost

    print(f"Bill so far: ${bill:.2f}")

    # Accommodation
    print("\nAccommodation")
    print("Unit cost: $1000 per night")
    print("Accommodation provides a place to sleep and rest between concerts.")

    accommodation = int(input("How many nights of accommodation would you like to book? "))
    accommodation_cost = accommodation * 1000
    bill = bill - accommodation_cost
    
    print(f"Bill so far: ${bill:.2f}")

    # Food
    print("\nFood")
    print("Unit cost: $50 per meal")
    print("Food keeps the party nourished throughout the tour.")

    food = int(input("How many meals would you like to buy? "))
    food_cost = food * 50
    bill = bill - food_cost
    
    print(f"Bill so far: ${bill:.2f}")

    # City Exploration Expenses
    print("\nCity Exploration Expenses")
    print("Unit cost: $30 per activity")
    print("This covers tourist attractions, shopping, and local activities.")

    exploration = int(input("How many activities would you like to do? "))
    exploration_cost = exploration * 30
    bill = bill - exploration_cost
    
    print(f"Bill so far: ${bill:.2f}")

    print(f"Your final amount of currency is ${bill:.2f}")


    
# ...and this is the actual "entry point", where my main function is called
main()
