import random

def rock_paper_scissors():
    options = ['rock', 'paper', 'scissors']

    print("Welcome to Rock, Paper, Scissors!")
    
    while True:
        user_choice = input("Enter rock, paper, or scissors (or 'exit' to quit): ").lower()

        if user_choice == 'exit':
            print("Thanks for playing! Goodbye!")
            return
        
        if user_choice in options:
            break

        print("Invalid choice. Please try again.")

    computer_choice = random.choice(options)

    print(f"\nYou chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (
        (user_choice == 'rock' and computer_choice == 'scissors') or
        (user_choice == 'paper' and computer_choice == 'rock') or
        (user_choice == 'scissors' and computer_choice == 'paper')
    ):
        print("You win!")
    else:
        print("You lose!")

if __name__ == "__main__":
    rock_paper_scissors()
