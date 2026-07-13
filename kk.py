import random
#print(dir(random))
#print(help(random))
lowest_num = 1
highest_num = 100
guesses = 0
correct_number = random.randint(lowest_num, highest_num)
is_running = True

while is_running:
    answere = input(f"take a guess between {lowest_num} and {highest_num}:(q for quit) ").lower()
    if answere == "q":
        break
    elif answere.isdigit() == False :
        print("you can't use letters exept q for quit!")
        print(f"please Enter a number between {lowest_num} and {highest_num}")
    elif int(answere)> highest_num or int(answere)< lowest_num:
        print(f"please Enter a number between {lowest_num} and {highest_num}")
    else:
        guesses += 1
        if int(answere)> correct_number :
            print("TOO HIGH ")
        if int(answere)< correct_number :
            print("TOO LOW")
        if int(answere) == correct_number:
            print("-------------------")
            print("    SCORE BORD     ")
            print("-------------------")

            print(f"you won! the correct answere is {correct_number}")
            print("-------------------")
            print(f"after {guesses} guesses, You did great.")

            x = input("do yo want to play more?(y for yes, n for no)").lower()
            while x != "y" and x != "n":
                print("please entre a valid answere(y or n): ")
                x = input("do yo want to play more?(y for yes, n for no)").lower()

            if x == "n":
                print("GAME OVER")
                is_running = False
            elif x == "y":
                guesses = 0
                correct_number = random.randint(lowest_num, highest_num)
                print(correct_number)