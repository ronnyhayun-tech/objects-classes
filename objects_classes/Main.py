from Character import Character

#three character objects from character class
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer",15)

#all three characters in a list
characters = [nova,ember,ash]

#numbered list of characters & return selected character
def choose_character():
    print("CHOOSE A CHARACTER:")

    for i, character in enumerate(characters):
        print(f"{i+1},{character.name}")

    choice = input("Enter character number: ")

    if choice not in ["1","2","3"]:
        print("ERROR: Invalid selection.")
        return None

    index = int(choice)-1
    return characters[index]

#menu for selected character
def edit_profile(character):
    print("EDIT CHARACTER PROFILE")
    print("1.Change name")
    print("2.Change role")
    print("3.Change attack power")
    print("4.Return to main menu")

    choice = input("Choose an option: ")

    if choice == "1":
        new_name = input("Enter the new name: ")

        
        if character.change_name(new_name):
            character.show_info()

    # Handle profile role changes.
    elif choice == "2":
        new_role = input("Enter the new role (warrior, mage, archer): ")

        if character.change_role(new_role):
            character.show_info()

    # Handle attack power changes.
    elif choice == "3":
        new_power = input("Enter the new attack power: ")

        # Check that the input contains a whole number before converting it.
        if new_power.isdigit():
            new_power = int(new_power)

            if character.change_attack_power(new_power):
                character.show_info()
        else:
            print("Error: Attack power must be a whole number between 1 and 50.")

    elif choice == "4":
        print("Returning to main menu.")

    else:
        print("Error: Invalid profile menu choice.")


# Run the main game menu until the player chooses to exit.
while True:
    print("\n========== ADVENTURE ARENA ==========")
    print("1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")

    choice = input("\nChoose an option: ")

    # Option 1: Display all character profiles.
    if choice == "1":
        print("\nYOUR TEAM")
        for character in characters:
            character.show_info()

    # Option 2: Allow one character to attack another.
    elif choice == "2":
        print("\nCHOOSE AN ATTACKER")
        attacker = choose_character()

        if attacker is not None:
            print("\nCHOOSE A TARGET")
            target = choose_character()

            if target is not None:
                if attacker == target:
                    print("Error: A character cannot attack themselves.")
                else:
                    attacker.attack(target)

    # Option 3: Allow a character to use a potion.
    elif choice == "3":
        character = choose_character()

        if character is not None:
            character.use_potion()

    # Option 4: Allow a character to train.
    elif choice == "4":
        character = choose_character()

        if character is not None:
            character.train()

    # Option 5: Allow a character to rest.
    elif choice == "5":
        character = choose_character()

        if character is not None:
            character.rest()

    # Option 6: Open the profile-editing menu.
    elif choice == "6":
        character = choose_character()

        if character is not None:
            edit_profile(character)

    # Option 7: Exit the game.
    elif choice == "7":
        print("\nThanks for playing Adventure Arena. Goodbye!")
        break

    # Handle invalid main menu selections.
    else:
        print("Error: Invalid menu choice. Please choose 1-7.")


# REFLECTION QUESTIONS

# 1. The name of my class is Character. The three variables i chose are Ember, nova, and ash.

# 2. Self is reffering to the Nova object and target refers to the Ember object In nova.attack(ember).

# 3. Ash's health stays the same because Nova's attack method only changes the health attribute of Ember.

# 4. If a character with 10 health takes 25 damage then their health becomes 0 , they get knocked out. It's not a negative number becuase that wouldn't make sense.

# 5. After nova.change_name("Blaze"), the menu displays Blaze. because the name attribute of the Nova object was updated, The variable nova still is talking about to the same Character object.
