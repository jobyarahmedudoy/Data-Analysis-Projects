# snake = -1 , water = 0, gun = 1

import random

computer_choice = random.choice([-1,0,1])
users_choice = input("Enter your choice (s/w/g) : ").strip().lower()

user_dict = {"s" : -1,"w" : 0, "g" : 1}
reverse_user_dict = {-1:"Snake",0:"Water",1:"Gun"}

if users_choice not in user_dict:
    print("Please enter s, w, or g")
else:
    user = user_dict[users_choice]
    print(f"You choose {reverse_user_dict[user]}\nComputer choose {reverse_user_dict[computer_choice]}")

    if (computer_choice == user):
        print("It's  a Draw")
    else :
        if(computer_choice == -1 and user == 0):
            print("Computer Won")
        elif (computer_choice == 0 and user == 1):
            print("Computer Won")
        elif (computer_choice == 1 and user == -1):
            print("Computer Won")
        elif(user == -1 and computer_choice == 0):
            print("You Won")
        elif (user == 0 and computer_choice == 1):
            print("You Won")
        elif (user == 1 and computer_choice == -1):
            print("You Won")
        else:
            print("Something is Wrong")