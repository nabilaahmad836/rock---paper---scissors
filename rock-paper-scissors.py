import random # Imported the random library for computer's choice

options = ('rock', 'paper', 'scissors') 

running = True 

while running: # For the program to keep running until the user ends it
    player = None 
    computer = random.choice(options)

    while player not in options: # To ensure the player enters a valid option
        player = input('Enter a choice (rock,paper,scissors): ').lower()

    print(f'player: {player}')
    print(f'computer: {computer}')

    if player == computer: # compare the choices and determine the outcome
        print("it's a tie!")
    elif player == 'rock' and computer == 'scissors':
        print('You win!')
    elif player == 'paper' and computer == 'rock':
        print('`You win!')
    elif player == 'scissors' and computer == 'paper':
        print('You win!')
    else:
        print('You lose!') 

    play_again = input('Play again? (y/n): ').lower() # Ask if the player want to play again
    if play_again != 'y':
        running = False 

print('Thanks for playing!')

