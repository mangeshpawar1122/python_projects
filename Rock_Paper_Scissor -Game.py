'''
working of project Rock Paper Scissor Game
1- input from user(rock, paper, scissor)
2- computer choice (computer will chose randomly not conditionally)
3- Result print


cases:
A- Rock
Rock -Rock = tie
Rock -paper = paper wins
Rock -scissor = rock wins


B- Paper
Paper -Rock = paper wins
Paper -paper = tie
Paper -scissor = scissor wins


C- Scissor
Scissor -Rock = rock wins
Scissor -paper = scissor wins
Scissor -scissor = tie
'''

import random
item_list=["Rock","Paper","Scissor"]

user_choice=input("Entetr your choice = (Rock / Paper / Scissor) = ")
computer_choice=random.choice(item_list)

print(f"user choice is ={user_choice}, computer choice is ={computer_choice}")

if user_choice==computer_choice:
    print("Both are same ,=> match tie")

elif user_choice=="Rock":
    if computer_choice=="Paper":
        print("Paper covers Rock => computer wins")
    else:
        print("Rock smashes Scissor => user wins")

elif user_choice=="Paper":
    if computer_choice=="Scissor":
        print("Scissor cuts paper => computer wins ")
    else:
        print("Paper covers Rock => user wins")

elif user_choice=="Scissor":
    if computer_choice=="Rock":
        print("Rock smashes Scissor => computer wins")
    else:
        print("Scissor cuts Paper => user wins")
else:
    print("Invalid input , please choose from Rock / Paper / Scissor is only valid and first letter should be capital")        