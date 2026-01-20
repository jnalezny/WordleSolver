from big_lists import words1, words2

all_answers = words1
all_guesses = words1 + words2

def process_list(input_list, eliminated_letters, required_letters, definitely, definitely_not):
    remaining = []

    for w in input_list:
        elim = False
        for e in eliminated_letters:
            if e in w:
                elim = True
        if not elim:
            remaining.append(w)

    remaining2 = []

    for r in remaining:
        req = True
        for required in required_letters:
            if not required in r:
                req = False
        if req:
            remaining2.append(r)

    remaining3 = []
    for s in remaining2:
        has_it_all = True
        for d in definitely:
            if not s[d[1]] == d[0]:
                has_it_all = False
        if has_it_all:
            remaining3.append(s)

    remaining4 = []
    for s in remaining3:
        has_some = False
        for d in definitely_not:
            if s[d[1]] == d[0]:
                has_some = True
        if not has_some:
            remaining4.append(s)

    stats = {
        "original list":len(input_list),
        "after required letter scan":len(remaining),
        "after eliminated letter scan":len(remaining2),
        "after known letter/location scan":len(remaining3),
        "after known wrong letter/location scan":len(remaining4)
    }

    #print("input list length " + str(len(input_list)))
    #print("after required letter scan " + str(len(remaining)))
    #print("after eliminated letter scan " + str(len(remaining2)))
    #print("after known letter/location " + str(len(remaining3)))
    #print("after known wrong letter/location " + str(len(remaining4)))
    return remaining4, stats


def two_words(target_word:str, test_word:str) -> str:
    """by wordle rules, this checks for letters thar are right in the right place (A),
    right letter in wrong place (B), wrong letter"""
    rtn = ''
    for i in range(0, len(target_word)):
        if target_word[i] == test_word[i]:
            rtn = rtn + 'A'
        else:
            got_one = False
            for j in range(0, len(test_word)):
                if target_word[i] == test_word[j]:
                    got_one = True
            if got_one:
                rtn += 'B'
            else:
                rtn += 'C'
    return rtn


def suggester(short_list:list):
    """this method is finding the possible guess that separates the solution space into
    the most possible different categories.  This can only suggest a guess in the list
    of possible answers."""
    best_guess = ''
    best_guess_count = 0
    best_guess_list = []

    for possible_guess in short_list:
        list_of_possibilities = []
        for possible_target in short_list:
            r2 = two_words(possible_guess, possible_target)
            list_of_possibilities.append(r2)

        possibilities_count = len(set(list_of_possibilities))
        # print("for guess " + possible_guess + " num of outcomes " + str(possibilities_count))
        if best_guess_count == possibilities_count:
            best_guess_list.append(possible_guess)
        if best_guess_count < possibilities_count:
            best_guess_list = [possible_guess]
            best_guess_count = possibilities_count
            best_guess = possible_guess
            #print("   for guess " + possible_guess + " there are " + str(possibilities_count) + " possibilities")

    print("good guesses {best_guess_list} which each have {possibilities_count} possibilities" )
    return best_guess


def suggester2(target_list:list, guess_list:list):
    """this method is finding the possible guess that separates the solution space into
    the most possible different categories.  This can suggest a guess that cannot possibly
    be the correct answer, but is helpful to divide the solution space up more."""
    best_guess = ''
    best_guess_count = 0
    best_guess_list = []

    for possible_guess in guess_list:
        list_of_possibilities = []
        for possible_target in target_list:
            r2 = two_words(possible_guess, possible_target)
            list_of_possibilities.append(r2)

        possibilities_count = len(set(list_of_possibilities))
        #print("for guess " + possible_guess + " num of outcomes " + str(possibilities_count))
        if best_guess_count == possibilities_count:
            best_guess_list.append(possible_guess)
        if best_guess_count < possibilities_count:
            best_guess_list = [possible_guess]
            best_guess_count = possibilities_count
            best_guess = possible_guess
            #print("   for guess " + possible_guess + " there are " + str(possibilities_count) + " possibilities")

    #print(f"equally good guesses {best_guess_list} each have {best_guess_count} possible answers" )
    return best_guess, best_guess_list, best_guess_count

def run_wordle(eliminated_letters:list, required_letters:list, definitely:list, definitely_not:list) -> bool:
    one_left = False
    short_list, stats = process_list(all_answers, eliminated_letters, required_letters, definitely, definitely_not)

    print(f"input list length {stats['original list']}")
    print(f"after required letter scan {stats['after required letter scan']}")
    print(f"after eliminated letter scan {stats['after eliminated letter scan']}")
    print(f"after known letter/location scan {stats['after known letter/location scan']}")
    print(f"after known wrong letter/location scan {stats['after known wrong letter/location scan']}")

    print("Possible Answers:")
    print(short_list)
    if len(short_list) == 1:
        print(f'Congratulations! the only possibility is "{short_list[0]}" ')
        one_left = True
    elif len(short_list) > 2:
        #print("  Looking for suggestions, using only possible answers")
        #suggestion = suggester(short_list)
        #print("suggestion is " + suggestion)

        suggestion, best_guess_list, best_guess_count = suggester2(short_list, all_guesses)
        print(f"Suggestion based on all possible guesses {suggestion}" )
        print(f"equally good guesses {best_guess_list} each have {best_guess_count} possible answers")
        if len(short_list) < 10:
            print(f"Since there are relatively few possibilities, you may only want to base the suggestions")
            print(f"on the list of possible answers, in case you get lucky")
            suggestion, best_guess_list, best_guess_count = suggester2(short_list, short_list)
            print(f"Suggestion based on all possible answers {suggestion}")
            print(f"equally good guesses {best_guess_list} each have {best_guess_count} possible answers")
    else:
        print("you have 2 choices, you might as well guess at this point")
    return one_left

"""good first guesses 
salet,reast,carte,caret,antre"""
""" also good trace, crate,react"""
