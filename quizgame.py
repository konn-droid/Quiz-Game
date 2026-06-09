def quiz_game():
    print("Welcome to the quiz game!")
    print("Which difficulty level do you want to play?")
    print("1: Easy")
    print("2: Medium")
    print("3: Hard")
    difficulty = int(input("Choose your difficulty: "))
    if difficulty == 1:
        print("Now we are going to play an easy quiz game!")
        print("Q. What is the largest mammal?")
        print("A. Blue Whale")
        print("B. Ostrich")
        print("C. Elephant")
        answer1=input("Choose your answer: ")
        if answer1.lower() == "a":
            print("Correct you win!")

        else:
            print("Wrong")

    elif difficulty == 2:
        print("Now we are going to play a moderate difficulty quiz game!")
        print("Q.What is the capital of U.S.A?")
        print("A. Toronto")
        print("B. London")
        print("C. Washington")
        answer2=input("Choose your answer: ")
        if answer2.lower() == "c":
            print("Correct you win!")


        else:
            print("Wrong")

    else:
        print("let us play a hard quiz game!")
        print("Q. What is the square of 19?")
        print("A. 361")
        print("B. 372")
        print("C. 343")
        answer3=input("Choose your answer: ")
        if answer3.lower() == "a":
            print("Correct you win!")
        else:
            print("Wrong")

    print("Thank you for playing this quiz game!")
    print("Do you want to play another quiz game?")
    print("1 for yes")
    print("2 for no")
    choice=int(input("What do you want to do?: "))
    if choice == 1:
         quiz_game()

    else:
        print("Goodbye!")


quiz_game()
