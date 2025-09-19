import random

def get_user_guess():
    """Prompts the user for input and returns it as an integer."""
    guess = int(input("Enter your guess: "))
    return guess

def play_game():
    """Main game loop where the user tries to guess the number."""
    number_to_guess = random.randint(1, 10)
    attempts = 0
    
    while True:
        guess = get_user_guess()
        attempts += 1
        
        if guess == number_to_guess:
            print_win_message(attempts)
            break
        else:
            print("Incorrect! Try again.")

def print_win_message(attempts):
    """Prints a message indicating the player has won."""
    print(f"Congratulations! You guessed the number in {attempts} attempts.")

def main():
    """Runs the game by calling other functions."""
    play_game()

if __name__ == "__main__":
    main()
 