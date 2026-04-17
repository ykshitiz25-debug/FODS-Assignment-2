import random

dice = random.randint(1, 6)
guess = int(input("Guess the dice value (1-6): "))

if guess == dice:
    print("😊 You guessed correctly!")
elif abs(guess - dice) == 1:
    print("😐 So close! It was", dice)
else:
    print("😞 Wrong guess! The dice was", dice)