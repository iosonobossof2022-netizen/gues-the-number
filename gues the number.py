'''
Maak een programma dat voldoet aan de volgende requirements:
Het programma kiest een willekeurig getal tussen de 1 en 100;

De gebruiker wordt gevraagd dit willekeurige getal te raden:

Als gebruiker een verkeerd antwoord geeft, dan mag gebruiker nogmaals raden;
Als de gebruiker een verkeerd antwoord geeft, dan geeft het programma aan of het antwoord hoger of lager is dan het willekeurige getal;
Het programma stop als de gebruiker het juiste getal geraden heeft;
Als gebruiker het juiste getal geraden heeft, dan geeft het programma aan in hoeveel beurten de gebruiker het juiste getal geraden heeft;
Het programma stopt als de gebruiker een getal kleiner dan 1 geeft;
Het programma stopt als de gebruiker een getal groter dan 100 geeft;
Het programma stopt als de gebruiker het woord stop typt.
'''
import random

random_num = random.randint(1, 100)
lives = 3

print("Welcome to play! You need to select a number from 1 to 100.")
print("You have 3 tries. Good Luck!")
print("Type 'stop' anytime to quit the game.")
print()

while lives > 0:
    user_input = input("Select a number from 1 to 100: ")

    if user_input.lower() == "stop":
        print("good bye! hope you enjoyed the game!")
        exit()

    if not user_input.isdigit():
        print("Invalid input! Please enter a number or 'stop'.")
        continue

    user_num = int(user_input)

    if user_num > 100 or user_num < 1:
        print("Number must be between 1 and 100!")
        print("You are kicked for not following the rules!")
        exit()

    if user_num == random_num:
        print("Congratulations! You guessed the number.")
        break
    elif user_num > random_num:
        print("Too high!")
        lives = lives - 1
    else:
        print("Too low!")
        lives = lives - 1

if lives == 0:
    print(f"Sorry, no lives left. You lost! The number was {random_num}.")
elif lives > 0:
    print(f"Good job! You had {lives} lives left.")
else:
    print(f"An unexpected error occurred! You have {lives} lives.")
    exit()
