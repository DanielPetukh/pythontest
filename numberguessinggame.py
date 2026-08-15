secret=19
print("Welcome to the random number guessing game!")
guess=int(input("Please select a number from 1 to 50:"))
i=5
if guess>50 or guess<1:
        print("Your number is either too big or too small. Please select a different number. Restart the game.")
else:
        print("Your guess is within the requirments.")
        while i>0 or guess==19:
            if guess==19:
                print("Congrats!")
            elif guess>=5:
                print("Warm. Try again!")
            elif guess==6 or guess==7 or guess==8 or guess==9 or guess==10 or guess==11 or guess==12 or guess==13 or guess==14 or guess==15 or guess==16 or guess==17 or guess==18:
                print("Hot! Try again.")
            elif guess==20 or guess==21 or guess==22 or guess==23 or guess==24 or guess==25:
                print("Cold! Try again.")
            else:
                print("Ice cold! Try again.")
if guess!=19:
    i=i-1
elif i==0:
    print("You are out of guesses! The secret number was:",secret)

