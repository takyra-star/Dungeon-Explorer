import random
import pickle
import os

def save_game(name, health, gold, explored, inventory):
    game_data = [name, health, gold, explored, inventory]

    with open("dungeon_save.dat", "wb") as file:
        pickle.dump(game_data, file)

    print("Game saved successfully!")

def load_game():
    if os.path.exists("dungeon_save.dat"):
        with open("dungeon_save.dat","rb") as file:
            game_data = pickle.load(file)

        print ("Game loaded sucessfully!")
        return game_data
    else:
        print ("No saved game found")
        return None

def explore(health, gold, goblin_health, skeleton_health, orc_health):
    encounter = random.randint(1,10)
    if encounter == 1 or encounter == 2 or encounter == 3 or encounter == 4:
        monster = random.randint(1,3)
        if monster == 1:
            print ("A Goblin appears!")
            print (f"Your Health: {health}")
            print (f"Goblin Health: {goblin_health}")
        elif monster == 2:
            print ("A Skeleton appears!")
            print (f"Your Health: {health}")
            print (f"Skeleton Health: {skeleton_health}")
        elif monster == 3:
            print ("An Orc appears!")
            print (f"Your Health: {health}")
            print (f"Orc Health: {orc_health}")
        
    elif encounter == 5 or encounter == 6 or encounter == 7:
        print ("treasure")
    elif encounter == 8 or encounter == 9:
        print ("healing potion")
    elif encounter == 10:
        print ("empty room")
    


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
    
    # Start Player Variables
    health = 100
    gold = 0
    explored = 0
    inventory = []
    # Monster start health
    goblin_health = 20
    skeleton_health = 30
    orc_health = 40
    
    while True:
        start_screen()
        start_choice = int(input("Enter your choice: "))

        if start_choice == 1:
            name = input("Enter your name: ")

            health = 100
            gold = 0
            explored = 0
            inventory = []

            print(f"Welcome to Dungeon Explorer, {name}!")
            print("You must survive 10 rooms to escape!")

        elif start_choice == 2:
            game_data = load_game()

            if game_data == None:
                continue

            name = game_data[0]
            health = game_data[1]
            gold = game_data[2]
            explored = game_data[3]
            inventory = game_data[4]

            print(f"Welcome back, {name}!")

        elif start_choice == 3:
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")
            continue

        # Main game loop
        while True:
            print()
            menu(name, health, gold, explored)

            choice = int(input("Enter a choice: "))

            if choice == 1:
                gold = explore(health, gold, goblin_health,
                               skeleton_health, orc_health)

            elif choice == 2:
                print("inventory")

            elif choice == 3:
                print("heal")

            elif choice == 4:
                save_game(name, health, gold, explored, inventory)

            elif choice == 5:
                print("Quitting...")
                break

            else:
                print("Invalid choice. Try again.")
          
        
    
                       



if __name__=="__main__":
    main()
