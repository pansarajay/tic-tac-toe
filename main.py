
import random

game = [ ["1","2","3"],
         ["4","5","6"],
         ["7","8","9"]
]

choice ={
    "1":[0,0] ,
    "2":[0,1] ,
    "3":[0,2] ,
    "4":[1,0] ,
    "5":[1,1] ,
    "6":[1,2] ,
    "7":[2,0] ,
    "8":[2,1] ,
    "9":[2,2] ,
}
number_of_user_moves=0
number_of_computer_moves=0
game_is_on =True
winning_moves=[[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9],[1,5,9],[3,5,7]]


def game_board ():
    for i in range(0,3):
        print(f"{game[i][0]} | {game[i][1]} | {game[i][2]}")
        if i<2 :
            print("----------")

user_moves=[]
pc_moves=[]


def game_start():
    global number_of_user_moves
    global number_of_computer_moves
    user_choice = input("give your choice ")
    computer_choice = str(random.randint(1,9))

    if int(user_choice)>9  :
        print("invalide choice ")
        user_choice = input("give your choice ")
    
    if user_choice in user_moves :
        print("choose another move")
        user_choice = input("give your choice")
        
    user_moves.append(user_choice)
    pc_moves.append(computer_choice)

    if computer_choice in pc_moves or computer_choice in user_moves  :
        computer_choice = str(random.randint(1,9))  


    game[choice[user_choice][0]][choice[user_choice][1]] = "O"
    number_of_user_moves+=1

    game[choice[computer_choice][0]][choice[computer_choice][1]] = "X"
    number_of_computer_moves+=1

def winner_checking(usermoves, computermoves):
    usermoves = list(map(int, usermoves))
    computermoves = list(map(int, computermoves))
    global game_is_on
    for moves in winning_moves:
        if all(move in usermoves for move in moves):
            print("User wins")
            return True

    for moves in winning_moves:
        if all(move in computermoves for move in moves):
            print("Computer wins")
            game_is_on=False
            return 
    if number_of_computer_moves+number_of_user_moves>=9:
        print("game draw")
        game_is_on=False
        return 
    return 


game_board()
game_start()
game_board()