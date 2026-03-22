secret = 67
count = 0
while count<=5:
    guess = int(input("Guess the number: "))
    if guess == secret:
        print("you guessed the number")
        print("you got it in", count, "guesses")
        break
    elif guess < secret:
        print("too low")
        count += 1
    else:
        print("too high")
        count += 1
    if count > 5:
        print("You are out of guesses. The number was", secret)
