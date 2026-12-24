#Student Name: Diya Hiren Shah
#Student Number: 101305628

# this imports the base module library file generated for me
import portfolio_game_base_module_for_101305628 as game

# this is my main function definition..
def main():

    print("Welcome to BTS Arirang World Tour")
    print("In this game we will prof:understand how artists on tours "
          "manage their expenses and how will they make their choices to survive"
          "in the game.")

    # Ask if the player wants to learn more
    answer = input("Would you like to learn more about the game? (Y/N:)")

    #Check
    if answer == "Y" or answer == "y":
        #Description about the game
        print("ABOUT THE GAME")
        print("You will manage a musical tour, make decisions,"
              "and keep track of your expenses.")
        print("BTS Arirang is a musical tour adventure where you"
              " will travel through the world of music and learn"
              "about important events in music history.\n")
        print("You will manage a group of performers and help them"
              " make decisions throughout their musical journey.")
        print("You will start with some amount of money and"
              " must carefully manage your expenses.\n")
        print("You may need to purchase resources such as hair and"
              " makeup products and other items for your tour.")
        print("Every purchase reduces your available money, so"
              " think carefully before making your decisions.\n")
        print("Your goal is to manage your budget while completing"
              " our musical tour and learning about music history.")
    else: #if no is choosen 
        print("Let's get started with the game!")

    # Choose the character player wants to be
    print("Which character do you want to choose?")
    print("1. A singer")
    print("2. A dancer")
    print("3. A music manager")

    role = input("What is your choice?")

    if role == "1":
        print("You chose to be a singer!")
        print("Choose your singing role:")
        print("1. Main vocalist")
        print("2. Backup vocalist")

        singer_role = input("What is your choice? ")

        if singer_role == "1":
            money = 1010000
            print("You are the main vocalist!")
            print("You will lead the main songs on the tour.")
            print("You start with $1010000.")

        elif singer_role == "2":
            money = 101000
            print("You are a backup vocalist!")
            print("You will support the main vocal performances.")
            print("You start with $101000.")

        else:
            money = 100000
            print("Invalid choice. You will be a backup vocalist.")
            print("You start with $100000.")

    # If the player chooses dancer
    elif role == "2":
        print("You chose to be a dancer!")
        print("Choose your dancing role:")
        print("1. Lead dancer")
        print("2. Supporting dancer")

        dancer_role = input("What is your choice? ")

        if dancer_role == "1":
            money = 150000
            print("You are the lead dancer!")
            print("You help lead the choreography and stage performances.")
            print("You start with $150000.")

        elif dancer_role == "2":
            money = 90000
            print("You are a supporting dancer!")
            print("You perform group choreography and support the team.")
            print("You start with $90000.")

        else:
            money = 100000
            print("Invalid choice. You will be a supporting dancer.")
            print("You start with $100000.")

    # If the player chooses music manager
    elif role == "3":
        print("You chose to be a music manager!")
        print("Choose your management role:")
        print("1. Tour manager")
        print("2. Promotion manager")

        manager_role = input("What is your choice? ")

        if manager_role == "1":
            money = 120000
            print("You are the tour manager!")
            print("You organize travel, schedules, and tour expenses.")
            print("You start with $120000.")

        elif manager_role == "2":
            money = 110000
            print("You are the promotion manager!")
            print("You help promote performances and connect with fans.")
            print("You start with $110000.")

        else:
            money = 100000
            print("Invalid choice. You will be a promotion manager.")
            print("You start with $100000.")

    else:
        money = 100000
        print("Invalid character choice. You will start as a singer.")
        print("You start with $100000.")
        
        
    # Display the starting budget for every character
    print("Your starting budget is $" + str(money))

    # Choose a destination
    print("Where would you like your tour to begin?")
    print("1. Toronto, Canada")
    print("2. Seoul, South Korea")
    print("3. Mumbai, India")

    destination = input("What is your choice? ")

    if destination == "1":
        print("Welcome to Toronto!")
        print("Music history lesson:")
        print("Canada has a rich musical history, including"
              "indigenous musical traditions and many popular artists.")
        money = money - 10000
        print("Your travel expenses are $10000.")
        print("Your remaining money is $" + str(money))

    elif destination == "2":
        print("Welcome to Seoul, South Korea!")
        print("Music history lesson:"
              "Traditional Korean music includes genres such as"
              "pansori. Modern K-pop has helped Korean music"
              "reach audiences around the world.")

        money = money - 20000

        print("Your travel expenses are $20000.")
        print("Your remaining money is $" + str(money))

    elif destination == "3":
        print("Welcome to Mumbai, India!")
        print("Music history lesson:"
              "India has rich classical music traditions,"
              "including Hindustani and Carnatic music.")
        print("Indian film music is also popular around the world.")

        money = money - 3000
        print("Your travel expenses are $3000.")
        print("Your remaining money is $" + str(money))

    else:
        print("Invalid destination choice.")
        
    # Choose a departure date
    print("Choose your departure date in 2026:")
    print("1. January 15, 2026")
    print("2. April 15, 2026")
    print("3. August 15, 2026")
    print("4. August 15, 2026")
    print("5. October 15, 2026")

    answer = input("Would you like to learn about the differences"
                    " between these dates? (Y/N): ")
    if answer == "Y" or answer == "y":
        if destination == "1":
            print()
            print("Seasonal guide for Toronto, Canada")
            print("January: Winter is very cold, and snow is possible.")
            print("March: Winter may continue, with chilly weather.")
            print("May: Spring weather is generally milder.")
            print("August: Summer is usually warm and good for outdoor events.")
            print("October: Autumn brings cooler weather and colourful leaves.")
            print("Recommendation: August is a good option for outdoor activities."
                      "Most artists are recommended to come during August")

        elif destination == "2":
            print()
            print("Seasonal guide for Seoul, South Korea")
            print("January: Winter is cold, so warm clothing is needed.")
            print("March: The weather starts warming up, but can be chilly.")
            print("May: Spring is often mild and comfortable.")
            print("August: Summer is hot and humid, with possible heavy rain.")
            print("October: Autumn is often cool and pleasant.")
            print("Recommendation: May or October can be comfortable for exploring Seoul.")

        elif destination == "3":
            print()
            print("Seasonal guide for Mumbai, India")
            print("January: The weather is generally warm and relatively dry.")
            print("March: Temperatures begin to rise.")
            print("May: Hot and humid weather is common.")
            print("August: Monsoon season brings frequent heavy rainfall.")
            print("October: The monsoon usually begins to withdraw, though rain can continue.")
            print("Recommendation: January is often a good option for outdoor activities.")


    else:
        print("No problem! You can choose your date now.")

        # Ask the player to choose a date
        date = input("What is your date choice? (1-5): ")

        if date == "1":
            print("You selected January 15, 2026.")
        elif date == "2":
            print("You selected March 15, 2026.")
        elif date == "3":
            print("You selected May 15, 2026.")
        elif date == "4":
            print("You selected August 15, 2026.")
        elif date == "5":
            print("You selected October 15, 2026.")
        else:
            print("Invalid date choice.")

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
        bill = start_money
        print(f"You start the tour with ${start_money:.2f} for all expenses")

        # Hair and Makeup
        print("\nHair and Makeup")
        print("Unit cost: $20 per product")
        print("Hair and makeup products help artists prepare for concerts.")

        hair_makeup = int(input("How many products would you like to buy? "))
        hair_makeup_cost = hair_makeup * 20

        if hair_makeup_cost > bill:
            print("Cannot afford this! Please enter a smaller amount.")
            hair_makeup = int(input("How many products would you like to buy? "))
            hair_makeup_cost = hair_makeup * 20

            if hair_makeup_cost > bill:
                print("Still too expensive! No hair and makeup products purchased.")
                hair_makeup_cost = 0

        bill = bill - hair_makeup_cost
        print(f"Bill so far: ${bill:.2f}")


        # Fuel
        print("\nFuel")
        print("Unit cost: $2 per litre")
        print("Fuel is required to travel between cities and concert venues.")

        fuel = int(input("How many litres would you like to buy? "))
        fuel_cost = fuel * 2

        if fuel_cost > bill:
            print("Cannot afford this! Please enter a smaller amount.")
            fuel = int(input("How many litres would you like to buy? "))
            fuel_cost = fuel * 2

            if fuel_cost > bill:
                print("Still too expensive! No fuel purchased.")
                fuel_cost = 0

        bill = bill - fuel_cost
        print(f"Bill so far: ${bill:.2f}")


        # Accommodation
        print("\nAccommodation")
        print("Unit cost: $1000 per night")
        print("Accommodation provides a place to sleep and rest between concerts.")

        accommodation = int(input("How many nights of accommodation would you like to book? "))
        accommodation_cost = accommodation * 1000

        if accommodation_cost > bill:
            print("Cannot afford this! Please enter a smaller amount.")
            accommodation = int(input("How many nights of accommodation would you like to book? "))
            accommodation_cost = accommodation * 1000

            if accommodation_cost > bill:
                print("Still too expensive! No accommodation booked.")
                accommodation_cost = 0

        bill = bill - accommodation_cost
        print(f"Bill so far: ${bill:.2f}")


        # Food
        print("\nFood")
        print("Unit cost: $50 per meal")
        print("Food keeps the party nourished throughout the tour.")

        food = int(input("How many meals would you like to buy? "))
        food_cost = food * 50

        if food_cost > bill:
            print("Cannot afford this! Please enter a smaller amount.")
            food = int(input("How many meals would you like to buy? "))
            food_cost = food * 50

            if food_cost > bill:
                print("Still too expensive! No meals purchased.")
                food_cost = 0

        bill = bill - food_cost
        print(f"Bill so far: ${bill:.2f}")


        # City Exploration Expenses
        print("\nCity Exploration Expenses")
        print("Unit cost: $30 per activity")
        print("This covers tourist attractions, shopping, and local activities.")

        exploration = int(input("How many activities would you like to do? "))
        exploration_cost = exploration * 30

        if exploration_cost > bill:
            print("Cannot afford this! Please enter a smaller amount.")
            exploration = int(input("How many activities would you like to do? "))
            exploration_cost = exploration * 30

            if exploration_cost > bill:
                print("Still too expensive! No activities purchased.")
                exploration_cost = 0

        bill = bill - exploration_cost
        print(f"Bill so far: ${bill:.2f}")

        print(f"Your final amount of currency is ${bill:.2f}")
        


    

# ...and this is the actual "entry point", where my main function is called
main()
