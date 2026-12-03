import random
import pickle
import os

def save_game(name, health, gold, inventory, rooms):
    game_data = [name, health, gold, inventory, rooms]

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






def explore(health, gold, rooms, inventory):
# ====================MONSTER ENCOUNTERS===============================================
    encounter = random.randint(1,10)
    if encounter == 1 or encounter == 2 or encounter == 3 or encounter == 4:
        monster = random.randint(1,3)
        

# _______________________Goblin____________________________________________
        if monster == 1:
            goblin_health = 20
            
            print ("A Goblin appears!")
            while True:
                print()
                print (f"Your Health: {health}")
                print (f"Goblin Health: {goblin_health}")
                print ()
                print ("1. Attack")
                print ("2. Run Away")
                choice = int(input("Enter your choice: "))
                
                # attacks
                if choice == 1:
                    player_damage = random.randint(8,15)
                    print (f"You attack the Goblin for {player_damage} damage!")
                    goblin_health -= player_damage
                    if goblin_health <= 0:
                        print("The Goblin has been defeated!")
                        print ("You earned 10 gold!")
                        gold += 10
                        rooms += 1
                        break
                    else:
                        goblin_damage = random.randint(3,8)
                        print (f"The Goblin attacks you! Dealing {goblin_damage} damage")
                        health -= goblin_damage
                        # player health check
                        if health < 0:
                            health = 0
                        if health == 0:
                            print("You have been defeated!")
                            break
                        
                # escapes
                elif choice == 2:
                    escape = random.randint (1,2)
                    if escape == 1:
                        print ("You escaped succefully and cleared the room!")
                        rooms += 1
                        break
                    else:
                        goblin_damage = random.randint(3,8)
                        print (f"Esacpe failed! The Goblin attacks and deals {goblin_damage} damage")
                        health -= goblin_damage
                        # player health check
                        if health < 0:
                            health = 0
                        if health == 0:
                            print("You have been defeated!")
                            break
                else:
                    print ("Invalid entry.")
                    
#___________________________Skeleton_______________________________________________________    
        elif monster == 2:
            skeleton_health = 30
            print ("A Skeleton appears!")
            while True:
                print()
                print (f"Your Health: {health}")
                print (f"Skeleton Health: {skeleton_health}")
                print ()
                print ("1. Attack")
                print ("2. Run Away")
                choice = int(input("Enter your choice: "))
                
                # attacks
                if choice == 1:
                    player_damage = random.randint(8,15)
                    print (f"You attack the Skeleton for {player_damage} damage!")
                    skeleton_health -= player_damage
                    if skeleton_health <= 0:
                        print("The Skeleton has been defeated!")
                        print ("You earned 10 gold!")
                        gold += 10
                        rooms += 1
                        break
                    else:
                        skeleton_damage = random.randint(5,10)
                        print (f"The Skeleton attacks you! Dealing {skeleton_damage} damage")
                        health -= skeleton_damage
                        # player health check
                        if health < 0:
                            health = 0
                        if health == 0:
                            print("You have been defeated!")
                            break
                        
                # escapes
                elif choice == 2:
                    escape = random.randint (1,2)
                    if escape == 1:
                        print ("You escaped succefully and cleared the room!")
                        rooms += 1
                        break
                    else:
                        skeleton_damage = random.randint(5,10)
                        print (f"Esacpe failed! The Skeleton attacks and deals {skeleton_damage} damage")
                        health -= skeleton_damage
                        # player health check
                        if health < 0:
                            health = 0
                        if health == 0:
                            print("You have been defeated!")
                            break
                else:
                    print ("Invalid entry.")

#_____________________________Orc______________________________________________________________
        elif monster == 3:
            orc_health = 40
            print ("An Orc appears!")
            while True:
                print()
                print (f"Your Health: {health}")
                print (f"Orc Health: {orc_health}")
                print ()
                print ("1. Attack")
                print ("2. Run Away")
                choice = int(input("Enter your choice: "))
                
                # attacks
                if choice == 1:
                    player_damage = random.randint(8,15)
                    print (f"You attack the Orc for {player_damage} damage!")
                    orc_health -= player_damage
                    if orc_health <= 0:
                        print("The Orc has been defeated!")
                        print ("You earned 10 gold!")
                        gold += 10
                        rooms += 1
                        break
                    else:
                        orc_damage = random.randint(7,12)
                        print (f"The Orc attacks you! Dealing {orc_damage} damage")
                        health -= orc_damage
                        # player health check
                        if health < 0:
                            health = 0
                        if health == 0:
                            print("You have been defeated!")
                            break
                        
                # escapes
                elif choice == 2:
                    escape = random.randint (1,2)
                    if escape == 1:
                        print ("You escaped succefully and cleared the room!")
                        rooms += 1
                        break
                    else:
                        orc_damage = random.randint(7,12)
                        print (f"Esacpe failed! The Orc attacks and deals {orc_damage} damage")
                        health -= orc_damage
                        # player health check
                        if health < 0:
                            health = 0
                        if health == 0:
                            print("You have been defeated!")
                            break
                else:
                    print ("Invalid entry.")

#=====================TREASURE ENCOUNTER==========================================================
    elif encounter == 5 or encounter == 6 or encounter == 7:
        treasure = random.randint (10,30)
        print (f"You found a treasure chest with {treasure} gold!")
        gold += treasure
        rooms += 1
#======================POTION ENCOUNTER=============================================================
    elif encounter == 8 or encounter == 9:
        print (f"You found a healing potion!")
        inventory.append("Healing Potion")
        rooms += 1
#=========================EMPTY ROOM ENCOUNTER=====================================================
    elif encounter == 10:
        print ("The room is empty.")
        rooms += 1

    return health, gold, rooms, inventory


def start_screen():
    print ("==== DUNGEON EXPLORER ====")
    print ("1. New Game")
    print ("2. Load Game")
    print ("3. Exit")

def menu(name,health,gold,rooms):
    print ("==== MAIN MENU ====")
    print (f"Player: {name}")
    print (f"Health: {health}")
    print (f"Gold: {gold}")
    print (f"Rooms Explored: {rooms}/10")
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
    inventory = []
    rooms = 0

    playing = True
    
    while playing:
        start_screen()
        start_choice = int(input("Enter your choice: "))

        if start_choice == 1:
            name = input("Enter your name: ")

            health = 100
            gold = 0
            rooms = 0
            inventory = []

            print(f"Welcome to Dungeon Explorer, {name}!")
            print("You must survive 10 rooms to escape!")

        elif start_choice == 2:
            print("test load")
            game_data = load_game()

            if game_data == None:
                continue

            name = game_data[0]
            health = game_data[1]
            gold = game_data[2]
            inventory = game_data[3]
            rooms = game_data[4]

            print(f"Welcome back, {name}!")
            if health <= 0:
                print("You were defeated. Start a new game")
                continue
            if rooms >= 10:
                print("CONGRATULATIONS! You escaped the dungeon! Start a new game")
                continue

        elif start_choice == 3:
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")
            continue

        # Main game loop
        while True:
            print()
            menu(name, health, gold, rooms)

            choice = int(input("Enter a choice: "))
#__________________Explore_________________________________________________________________
            if choice == 1:
                health, gold, rooms, inventory = explore(health, gold, rooms, inventory)
                if health <= 0:
                    print("GAME OVER! You have been defeated!")
                    save_game(name, health, gold, inventory, rooms)
                    playing = False
                    break

                elif rooms >= 10:
                    print("CONGRATULATIONS! You escaped the dungeon!")
                    save_game(name, health, gold, inventory, rooms)
                    break
#__________________Inventory_______________________________________________________________
            elif choice == 2:
                print("==== YOUR INVENTORY ====")

                if len(inventory) == 0:
                    print("Your inventory is empty.")
                else:
                    for item in inventory:
                        print(item)
#__________________Heal______________________________________________________________________
            elif choice == 3:
                if "Healing Potion" in inventory:
                    if health == 100:
                        print("Your health is already full!")
                    else:
                        health += 25

                        if health > 100:
                            health = 100

                        inventory.remove("Healing Potion")
                        print("You used a Healing Potion!")
                        print(f"Your health is now {health}.")
                else:
                    print("You don't have any healing potions!")
#___________________Save_____________________________________________________________________
            elif choice == 4:
                save_game(name, health, gold, inventory, rooms)
#___________________Quit/Invalid_____________________________________________________________
            elif choice == 5:
                print("Quitting...")
                playing = False
                break

            else:
                print("Invalid choice. Try again.")
          
        
    
                       



if __name__=="__main__":
    main()
