"""Project Two starter for the student's text-based adventure game."""

# Student Name: Samara Samano

def show_instructions():
    """Display the game objective and available commands."""
    print("Welcome to Moonlight Carnival!")
    print("You are trapped inside an abandoned amusement park.")
    print("Collect all six items before entering the Control Room.")
    print("Avoid the Security Director until you have collected everything.")
    print("Movement commands: go north, go south, go east, go west")
    print("Item commands: get item name")



def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print("\nYou are in the", current_room)
    print("Inventory:", inventory)

    if "item" in rooms[current_room]:
        print("You see a", rooms[current_room]["item"])

    print("----------------------------------------")



def main():
    """Run the main gameplay loop."""
    rooms = {
        "Main Gate": {
            "west": "Gift Shop",
            "south": "Control Room"
        },
        "Gift Shop": {
            "east": "Main Gate",
            "south": "Arcade",
            "item": "Flashlight"
        },
        "Arcade": {
            "north": "Gift Shop",
            "south": "Haunted House",
            "east": "Control Room",
            "item": "Ticket Stub"
        },
        "Haunted House": {
            "north": "Arcade",
            "east": "Ferris Wheel",
            "item": "Rusty Key"
        },
        "Ferris Wheel": {
            "west": "Haunted House",
            "east": "Funhouse",
            "north": "Control Room",
            "item": "Fuse"
        },
        "Funhouse": {
            "west": "Ferris Wheel",
            "north": "Carousel",
            "item": "First-Aid Kit"
        },
        "Carousel": {
            "south": "Funhouse",
            "west": "Control Room",
            "item": "Gate Pass"
        },
        "Control Room": {
            "north": "Main Gate",
            "west": "Arcade",
            "south": "Ferris Wheel",
            "east": "Carousel"
        }
    }

    current_room = "Main Gate"
    inventory = []

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)

        if current_room == "Control Room":
            if len(inventory) == 6:
                print("Congratulations! You collected all six items!")
                print("You escaped the Security Director!")
            else:
                print("The Security Director caught you!")
                print("GAME OVER!")

            break

        command = input("Enter your move: ").strip().lower()

        if command.startswith("go "):
            direction = command[3:]

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print("You cannot go that way. Try another direction.")

        elif command.startswith("get "):
            item_name = command[4:].strip().lower()

            if "item" in rooms[current_room]:
                room_item = rooms[current_room]["item"]

                if item_name == room_item.lower():
                    inventory.append(room_item)
                    print("You collected the", room_item + "!")
                    del rooms[current_room]["item"]
                else:
                    print("That item is not in this room.")
            else:
                print("There is no item to collect in this room.")

        else:
            print("Invalid command. Use 'go direction' or 'get item name'.")


if __name__ == "__main__":
    main()
