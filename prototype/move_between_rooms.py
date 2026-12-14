"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


current_room = "Great Hall"

while current_room != "exit":
    print("\nYou are currently in the", current_room)
    command = input(
        "Enter a command (go north, go south, go east, go west, or exit): "
    ).lower()

    if command == "exit":
        current_room = "exit"
        print("Thanks for playing!")

    elif command.startswith("go "):
        direction = command[3:]

        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
            print("You moved to the", current_room)
        else:
            print("You cannot go that way!")

    else:
        print("Invalid command. Please try again.")


# TODO: Run and debug all milestone cases in prototype/README.md.
