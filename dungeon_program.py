def explore():
    print ("exploring room")


def start_screen():
    print ("==== DUNGEON EXPLORER ====")
    print ("1. New Game")
    print ("2. Load Game")
    print ("3. Exit")

def menu(name,health,gold,explored):
    print ("==== MAIN MENU ====")
    print (f"Player: {name}")
    print (f"Health: {health}")
    print (f"Gold: {gold}")
    print (f"Rooms Explored: {explored}/10")
    print ()
    print ("1. Explore Next Room")
    print ("2. View Inventory")
    print ("3. Use Healing Potion")
    print ("4. Save Game")
    print ("5. Quit Game")
    print()

def main():
    start_screen()
    health = 100
    gold = 0
    explored = 0
    while True:
        start_choice = int(input("Enter your choice: "))
        if start_choice == 2:
            print ("load game")
        elif start_choice == 3:
            print ("Goodbye!")
            break
        elif start_choice == 1:
            name = input("Enter your name: ")
            print (f"Welcome to Dungeon Explorer, {name}")
            print ("You must survive 10 rooms to escape!")
            while True:
                print ()
                menu(name,health,gold,explored)
                choice = int(input("Enter a choice: "))
                if choice == 1:
                    explore()
                elif choice == 2:
                    print ("inventory")
                elif choice == 3:
                    print ("heal")
                elif choice == 4:
                    print ("save")
                elif choice == 5:
                    print ("quitting...")
                    break
            
        
    
                       



if __name__=="__main__":
    main()
