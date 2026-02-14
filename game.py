def check_winner(ticket, called_numbers):
    return set(ticket).issubset(set(called_numbers))

print("WELCOME TO THE TAMBOLA GAME")

players = {}

num_players = int(input("Enter number of players: "))

for i in range(1, num_players + 1):
    while True:
        try:
            print(f"\nPlayer {i}, enter 5 unique numbers between 1 and 20:")
            ticket = list(map(int, input().replace(",", " ").split()))

            if len(ticket) != 5:
                print("Enter exactly 5 numbers.")
            elif len(set(ticket)) != 5:
                print("Numbers must be unique.")
            elif any(num < 1 or num > 20 for num in ticket):
                print("Numbers must be between 1 and 20.")
            else:
                players["Player " + str(i)] = ticket
                break
        except ValueError:
            print("Invalid input. Enter only numbers.")

print("\n🎉 Game Started!")
print("You will now call the lottery numbers.")
print("Type 'stop' anytime to end the game.\n")

called_numbers = []

while True:
    user_input = input("Call a number (1-20): ")

    if user_input.lower() == "stop":
        print("\nGame Stopped.")
        break

    try:
        number = int(user_input)

        if number < 1 or number > 20:
            print(" Number must be between 1 and 20.")
            continue

        if number in called_numbers:
            print(" Number already called !! try with diff no")
            continue

        called_numbers.append(number)

        print("Called Numbers:", called_numbers)

        for name, ticket in players.items():
            if check_winner(ticket, called_numbers):
                print("\n Winner is", name)
                print("Winning Ticket:", ticket)
                print("Final Called Numbers:", called_numbers)
                exit()

    except ValueError:
        print("Please enter a valid number.")