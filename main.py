"""Outline of a wordle solving program"""

from wordle2 import run_wordle

done = False

eliminated_letters = []
required_letters = []
definitely = []
definitely_not = []


def is_good_guess(guess:str) -> bool:
    if len(guess) != 5:
        return False
    else:
        return True

def is_good_result(result:str) -> bool:
    if len(result) != 5:
        print("The result needs to be 5 characters long")
        return False
    for i in range(len(result)):
        if result[i] not in ['g','y','b','G','Y','B']:
            print("The result can only be G,Y,B characters")
            return False
    return True

if __name__ == '__main__':
    guess_number = 1

    while not done:
        good_guess = False
        print(f">>>>>>>>>>   {guess_number}   <<<<<<<<<<")
        while (not good_guess):
            guess = input("What is your guess?")
            if is_good_guess(guess):
                guess = guess.lower()
                good_guess = True
        good_result = False
        while (not good_result):
            result = input("What was the result?(G,Y,B)")
            if is_good_result(result):
                result = result.lower()
                good_result = True
        if result == "ggggg":
            done = True
        else:
            for i in range(0,5):
                if result[i] == 'b': #this letter is not in the solution at all
                    if guess[i] in required_letters:
                        #add this letter in this spot as eliminated
                        letter_place = (guess[i], i)
                        if letter_place not in definitely_not:
                            definitely_not.append(letter_place)
                    else:
                        #add to the global list of eliminated letters
                        if guess[i] not in eliminated_letters:
                            eliminated_letters.append(guess[i])
                if result[i] == 'g': #this is right letter, right place
                    if guess[i] not in required_letters:
                        required_letters.append(guess[i])
                    letter_place = (guess[i],i)
                    if letter_place not in definitely:
                        definitely.append(letter_place)
                if result[i] == 'y':
                    if result[i] not in required_letters:
                        required_letters.append(guess[i])
                    letter_place = (guess[i], i)
                    if letter_place not in definitely_not:
                        definitely_not.append(letter_place)

            # add result information to information arrays
            #run update, give stats and suggestions
            if run_wordle(eliminated_letters, required_letters, definitely, definitely_not):
                done = True

            guess_number += 1



