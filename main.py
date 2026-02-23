
import random

game = [ ["1","2","3"],
         ["3","5","6"],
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

def game_board ():
    for i in range(0,3):
        print(f"{game[i][0]} | {game[i][1]} | {game[i][2]}")
        if i<2 :
            print("----------")

user_moves=[]


def game_start():
    user_choice = input("give your choice ")
    computer_choice = str(random.randint(0,9))

    if int(user_choice)>9 :
        print("invalide choice ")
        user_choice = input("give your choice ")
    
    if user_choice in user_moves :
        print("choose another move")
        user_choice = input("give your choice")
        
    user_moves.append(user_choice)

    game[choice[user_choice][0]][choice[user_choice][1]] = "O"
    game[choice[computer_choice][0]][choice[computer_choice][1]] = "X"

for i in range (0,3) :
    game_start()
    game_board()
