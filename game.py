# Aviel Oiknine 329969612
# David Ceylon 1741736

import copy

# Global variables for the connect four game
ROWS = 6
COLS = 7

VIC = 10**20      # The value of a winning board (for the computer)
LOSS = -VIC       # The value of a losing board (for the computer)
TIE = 0           # The value of a tie
SIZE = 4          # The length of a winning sequence
COMPUTER = SIZE+1 # The computer's marker (e.g. 5 if SIZE=4)
HUMAN = 1         # The human's marker

# The state of the game is a list of:
# 0. The board (matrix of ints: 0 for empty, COMPUTER or HUMAN)
# 1. Heuristic value of the board
# 2. Whose turn: HUMAN or COMPUTER
# 3. Number of empty cells

def create():
    # Create and return an empty board. The human starts first.
    board = []
    for i in range(ROWS):
        board = board + [COLS * [0]]  # Add empty row
    return [board, 0.00001, HUMAN, ROWS * COLS]  # Initial game state

def value(s):
    # Returns the heuristic value of the state
    return s[1]

def printState(s):
    # Print the board to the screen
    print("\n" + "      " + "     ".join(str(i) for i in range(COLS)))
    print("   +" + "-----+" * COLS)
    for r in range(ROWS):
        print("   |", end="")
        for c in range(COLS):
            cell = s[0][r][c]
            if cell == COMPUTER:
                print("  X  |", end="")  # Computer move
            elif cell == HUMAN:
                print("  O  |", end="")  # Human move
            else:
                print("     |", end="")  # Empty
        print("\n   +" + "-----+" * COLS)

    # End game message
    if value(s) == VIC:
        print("Ha ha ha I won!")
    elif value(s) == LOSS:
        print("You did it!")
    elif value(s) == TIE:
        print("It's a TIE")

def isFinished(s):
#Seturns True iff the game ended
    return s[1] in [LOSS, VIC, TIE]

def isHumTurn(s):
#Returns True iff it the human's turn to play
    return s[2]==HUMAN

def whoIsFirst(s):
#The user decides who plays first
    if int(input("Who plays first? 1-me / anything else-you. : "))==1:
        s[2]=COMPUTER
        makeMove(s, 3)  # computer plays immediately in the middle column
    else:
        s[2]=HUMAN

def checkSeq(s,r1,c1,r2,c2):
# r1, c1 are in the board. if r2,c2 not on board returns 0.
# Checks the seq. from r1,c1 to r2,c2. If all X returns VIC. If all O returns LOSS.
# If no Os returns 1. If no Xs returns -1, Othewise returns 0.
    if r2<0 or c2<0 or r2>=len(s[0]) or c2>=len(s[0][0]):
        return 0 #r2, c2 are illegal
    dr=(r2-r1)//(SIZE-1) #the horizontal step from cell to cell
    dc=(c2-c1)//(SIZE-1) #the vertical step from cell to cell
    sum=0
    for i in range(SIZE):#summing the values in the seq.
        sum+=s[0][r1+i*dr][c1+i*dc]
    if sum==COMPUTER*SIZE:
        return VIC
    if sum==HUMAN*SIZE:
        return LOSS
    if sum>0 and sum<COMPUTER:
        return -1
    if sum>0 and sum%COMPUTER==0:
        return 1
    return 0

def makeMove(s, col):
    # Makes a move in the selected column
    # This function also updates the heuristic value of the state

    # Find the lowest empty row in the column
    for row in reversed(range(ROWS)):
        if s[0][row][col] == 0:
            s[0][row][col] = s[2]  # Mark the board with current player's number
            s[3] -= 1  # Reduce empty cells count
            break
    else:
        return  # Column is full, invalid move

    # Change turn
    s[2] = HUMAN if s[2] == COMPUTER else COMPUTER

    # We now want to calculate the heuristic value of the current board state.
    # This means we will try to give a score to the board to see how "good" it is
    # for the player who is going to play next.

    s[1] = 0.00001  # Start with a very small value (not zero, to avoid equality issues).

    # These are the 4 directions we need to check for a possible winning line of 4:
    # (1) (0, 1)   => right (horizontal)
    # (2) (1, 0)   => down (vertical)
    # (3) (1, 1)   => diagonal down-right
    # (4) (1, -1)  => diagonal down-left
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]

    # Loop over each cell in the board
    for r in range(ROWS):
        for c in range(COLS):
            # For each cell, check all 4 directions
            for dr, dc in directions:
                # r + (SIZE - 1) * dr is the last row in the sequence
                # c + (SIZE - 1) * dc is the last column in the sequence
                # checkSeq returns:
                #   - VIC if the computer wins,
                #   - LOSS if the human wins,
                #   - or a small positive/negative value to help the AI decide.
                t = checkSeq(s, r, c, r + (SIZE - 1) * dr, c + (SIZE - 1) * dc)

                # If we find a winning or losing situation, we stop.
                if t == VIC or t == LOSS:
                    s[1] = t  # Assign the final value (win or lose)
                    return
                else:
                    s[1] += t  # Add this small value to help choose best move later

    # Finally, if there are no more empty cells and nobody has won, it's a tie.
    if s[3] == 0:
        s[1] = TIE  # TIE is a constant with value 0


def inputMove(s):
    # Ask the user to enter a column and play that move
    printState(s)
    flag = True
    while flag:
        move = int(input("\nEnter your next move (column 0 to 6): "))
        if move < 0 or move > 6 or s[0][0][move] != 0:
            print("Illegal move.")  # If column is full or invalid index
        else:
            flag = False
            makeMove(s, move)  # Apply move

def getNext(s):
    # Returns a list of possible next states
    ns = []

    for c in range(COLS):
        if s[0][0][c] == 0:  # If the top cell in column is empty, the column is not full
            tmp = copy.deepcopy(s)  # Copy current state
            makeMove(tmp, c)        # Try move in this column
            ns.append(tmp)          # Add resulting state to list

    # The order of states in ns is from left (column 0) to right (column 6)
    # This is good because the center column is in the middle of the list,
    # and will be tried first by minimax (with alpha-beta pruning).

    return ns

""" (XO)
import copy
VIC=10**20 #The value of a winning board (for max) 
LOSS=-VIC #The value of a losing board (for max)
TIE=0 #The value of a tie
SIZE=3 #The length of a winning sequence
COMPUTER=SIZE+1 #Marks the computer's cells on the board
HUMAN=1 #Marks the human's cells on the board

'''
The state of the game is represented by a list of 4 items:
0. The game board - a matrix (list of lists) of ints. Empty cells = 0,
   the comp's cells = COMPUTER and the human's = HUMAN
1. The heuristic value of the state.
2. Who's turn is it: HUMAN or COMPUTER
3. number of empty cells
'''
def create():
#Returns an empty board. The human plays first.
    board=[]
    for i in range(3):
        board=board+[3*[0]]
    return [board, 0.00001, HUMAN, 9]

def value(s):
#Returns the heuristic value of s
    return s[1]

def printState(s):
#Prints the board. The empty cells are printed as numbers = the cells name(for input)
#If the game ended prins who won.
    for r in range(len(s[0])):
        print("\n -- -- --\n|", end="")
        for c in range(len(s[0][0])):
            if s[0][r][c]==COMPUTER:
                print("X |", end="")
            elif s[0][r][c]==HUMAN:
                print("O |", end="")
            else:
                print(r*3+c,"|", end="")
    print("\n -- -- --\n")
    if value(s)==VIC:
        print("Ha ha ha I won!")
    elif value(s)==LOSS:
        print("You did it!")
    elif value(s)==TIE:
        print("It's a TIE")

def isFinished(s):
#Seturns True iff the game ended
    return s[1] in [LOSS, VIC, TIE]

def isHumTurn(s):
#Returns True iff it the human's turn to play
    return s[2]==HUMAN

def whoIsFirst(s):
#The user decides who plays first
    if int(input("Who plays first? 1-me / anything else-you. : "))==1:
        s[2]=COMPUTER
    else:
        s[2]==HUMAN

def checkSeq(s,r1,c1,r2,c2):
# r1, c1 are in the board. if r2,c2 not on board returns 0.
# Checks the seq. from r1,c1 to r2,c2. If all X returns VIC. If all O returns LOSS.
# If no Os returns 1. If no Xs returns -1, Othewise returns 0.
    if r2<0 or c2<0 or r2>=len(s[0]) or c2>=len(s[0][0]):
        return 0 #r2, c2 are illegal
    dr=(r2-r1)//(SIZE-1) #the horizontal step from cell to cell
    dc=(c2-c1)//(SIZE-1) #the vertical step from cell to cell
    sum=0
    for i in range(SIZE):#summing the values in the seq.
        sum+=s[0][r1+i*dr][c1+i*dc]
    if sum==COMPUTER*SIZE:
        return VIC
    if sum==HUMAN*SIZE:
        return LOSS
    if sum>0 and sum<COMPUTER:
        return -1
    if sum>0 and sum%COMPUTER==0:
        return 1
    return 0

def makeMove(s,r,c):
# Puts mark (for huma. or comp.) in r,c
# switches turns
# and re-evaluates the heuristic value.
# Assumes the move is legal.
    s[0][r][c]=s[2] # marks the board
    s[3]-=1 # one less empty cell
    s[2]=COMPUTER+HUMAN-s[2] # switches turns
    dr=[-SIZE+1, -SIZE+1, 0, SIZE-1] # the next lines compute the heuristic val.
    dc=[0, SIZE-1, SIZE-1, SIZE-1]
    s[1]=0.00001
    for row in range(len(s[0])):
        for col in range(len(s[0][0])):
            for i in range(len(dr)):
                t=checkSeq(s,row,col,row+dr[i],col+dc[i])
                if t in [LOSS,VIC]:
                    s[1]=t
                    return
                else:
                    s[1]+=t
    if s[3]==0:
        s[1]=TIE
    
   
def inputMove(s):
# Reads, enforces legality and executes the user's move.
    printState(s)
    flag=True
    while flag:
        move=int(input("Enter your next move: "))
        r=move//3
        c=move%3
        if r<0 or r>=len(s[0]) or c<0 or c>=len(s[0][0]) or s[0][r][c]!=0:
            print("Ilegal move.")
        else:
            flag=False
            makeMove(s,r,c)
        
def getNext(s):
# returns a list of the next states of s
    ns=[]
    for r in range(len(s[0])):
        for c in range(len(s[0][0])):
            if s[0][r][c]==0:
                tmp=copy.deepcopy(s)
                makeMove(tmp,r,c)
                ns+=[tmp]
    return ns
    

"""