import random

def roll_dice():
    return random.randint(1, 6)

def play_game():
    print("\n--- New Round ---")

    player = roll_dice()
    computer = roll_dice()

    print(f"You rolled: {player}")
    print(f"Computer rolled: {computer}")

    if player > computer:
        print("Result: You win!")
    elif player < computer:
        print("Result: Computer wins!")
    else:
        print("Result: It's a draw!")

def menu():
    while True:
        print("\n=== Dice Roll Game ===")
        print("1. Play Game")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            play_game()
        elif choice == "2":
            print("Exiting game. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

menu()