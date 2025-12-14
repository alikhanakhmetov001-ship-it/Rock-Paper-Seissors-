import random

print("Hello my friend")
options=["камень","ножницы","бумага"]
computer_choice=random.choice(options)
player_score=0
computer_score=0
while player_score<3 and computer_score<3:
    user_choice=input("введите камень,ножнецы или бумага:")
    computer_choice = random.choice(options)
    if user_choice==computer_choice:
        print("ничья")
        print("У компьютера:",computer_score)
        print("У вас:",player_score)
    elif (
            (user_choice=="ножницы" and computer_choice=="бумага") or
            (user_choice=="камень" and computer_choice=="ножницы") or
            (user_choice=="бумага"  and computer_choice=="камень")
     ):
        player_score+=1
        print("ВЫ ВЫЙГРАЛИ РАУНД")
        print("у вас:",player_score)
        print("У компьютера",computer_score)
    else:
        computer_score+=1
        print("ВЫ ПРОИГРАЛИ РАУНД")
        print("у вас:",player_score)
        print("У компьютера",computer_score)
if computer_score==3:
    print("вы проиграли со счетом ",computer_score,":",player_score)
elif player_score==3:
    print("вы выйграли со счетом ",computer_score,":",player_score)







