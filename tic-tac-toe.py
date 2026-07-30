import random

# Define the game board
board =[
    '-', '-', '-',
    '-', '-', '-',
    '-', '-', '-']
currentPlayer = 'X'
winner = None
gameRunning =  True

# print the game board
def printBoard(board):
    print(board[0] + '|' + board[1] + '|' + board[2])
    print('-----')
    print(board[3] + '|' + board[4] + '|' + board[5])
    print('-----')
    print(board[6] + '|' + board[7] + '|' + board[8])
    print('-----')

# Take player input
def playerInput(board):
     while True:
        try:
            move = int(input("Enter a position (1-9): "))

            if move >= 1 and move <= 9 and board[move - 1] == '-':
                board[move - 1] = currentPlayer
                break
            else:
                print("Invalid move. Try again.")

        except ValueError:
            print("Please enter a valid number.")

# AI Move
def aiMove(board):
    availableMoves = []

    for i in range(9):
        if board[i] == '-':
            availableMoves.append(i)

    if len(availableMoves) > 0:
        move = random.choice(availableMoves)
        board[move] = 'O'
        print(f"AI chooses position {move + 1}")

# Check Horizontal win
def checkHorizontal(board):
    global winner
    if board[0] == board[1] == board[2] and board[1] != '-':
        winner = board[0]
        return True
    elif board[3] == board[4] == board[5] and board[3] != '-':
        winner = board[3]
        return True
    elif board[6] == board[7] ==  board[8] and board[6] != '-':
        winner = board[6]
        return True
    return False


# Check vertical win
def checkRow(board):
    global winner
    if board[0] == board[3] == board[6] and board[0] != '-':
        winner = board[0]
        return True
    elif board[1] == board[4] == board[7] and board[1] != '-':
        winner = board[1]
        return True
    elif board[2] == board[5] ==  board[8] and board[8] != '-':
        winner = board[2]
        return True
    return False

# Check Diagonal win
def checkDiag(board):
    global winner
    if board[0] == board[4] == board[8] and board[0] != '-':
        winner = board[0]
        return True
    elif board[2] == board[4] == board[6] and board[2] != '-':
        winner = board[2]
        return True
    return False

# Check for tie 
def checkTie(board):
    global gameRunning
    if '-' not in  board:
        printBoard(board)
        print("It's a tie")
        gameRunning = False

# Check for winner
def checkWin(board):
    global gameRunning
    if checkDiag(board) or checkHorizontal(board) or checkRow(board):
        print(f'The winner is {winner}')
        gameRunning = False 


# switch player
def switchPlayer():
    global currentPlayer
    if currentPlayer =='X':
        currentPlayer = 'O'
    else:
        currentPlayer = 'X'


# Main Game Loop
def playGame():

    global gameRunning

    print("Welcome to Tic-Tac-Toe!")
    print("You are X")
    print("AI is O")
    print()

    while gameRunning:

        printBoard(board)

        if currentPlayer == 'X':
             playerInput(board)
        else:
            aiMove(board)

        checkWin(board)

        if gameRunning:
            checkTie(board)

        if gameRunning:
            switchPlayer()

# Call the main game loop
playGame()





    


