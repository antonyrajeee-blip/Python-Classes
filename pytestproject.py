secret_num = 25

print("you get 5 guesses")
player_guess = int(input("Guess a number from 1 - 50:   "))

if player_guess == 25:
        print("You guessed it right")
else:
    print("No, your incorrect!")
    player_guess = int(input("Guess a number from 1 - 50:   "))