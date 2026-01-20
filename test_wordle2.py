from wordle2 import two_words, process_list, suggester2


class TestWordle:
    def test_two_words_disjoint(self):
        assert two_words('aaaaa', 'bbbbb') == "CCCCC"

    def test_two_words_copy(self):
        assert two_words('aaaaa', 'aaaaa') == "AAAAA"

    def test_two_words_wrong_place(self):
        assert two_words('abcde', 'bcdea') == "BBBBB"

    def test_two_words_mix(self):
        assert two_words('abcde', 'acbxy') == "ABBCC"

    def test_process_list_eliminated_letters(self):
        input_list = ['ocean','pecan','olden','slink','blast']
        eliminated_letters = ['o','c','d','k']
        required_letters = []
        definitely = []
        definitely_not = []
        short_list, stats = process_list(input_list, eliminated_letters, required_letters, definitely, definitely_not)
        assert short_list == ['blast']


    def test_process_list_definitely(self):
        input_list = ['ocean', 'pecan', 'olden', 'slink', 'blast']
        eliminated_letters = []
        required_letters = []
        definitely = [('c',2)]
        definitely_not = []
        short_list, stats = process_list(input_list, eliminated_letters, required_letters, definitely, definitely_not)
        assert short_list == ['pecan']


    def test_process_list_definitely_not(self):
        input_list = ['ocean', 'pecan', 'olden', 'slink', 'blast']
        eliminated_letters = []
        required_letters = ['c']
        definitely = []
        definitely_not = [('c',2)]
        short_list, stats = process_list(input_list, eliminated_letters, required_letters, definitely, definitely_not)
        assert short_list == ['ocean']


    def test_suggester(self):
        input_list = ['awake','blush','focal','evade','naval']
        all_guesses = ['avble','zebra','qqqqq'] #an artificial list, where the first word is designed to distinguish between
        #these input list words perfectly, and the others do a poor job of distinguishing things.
        suggestion, best_guess_list, best_guess_count = suggester2(input_list, all_guesses)
        assert suggestion == 'avble'

