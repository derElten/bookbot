import sys
from stats import counting_words
from stats import character_counter
from stats import ranking_letters

def get_book_text(path_to_file) :
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

    

    

def main():
    if len(sys.argv) == 1:
        print('Usage: python3 main.py <path_to_book>')
        sys.exit(1)
    where_book = sys.argv[1] #'books/frankenstein.txt'
    raw_text = get_book_text(where_book)
    num_words = counting_words(raw_text)
    sorted_shite = ranking_letters(raw_text)

    #output
    

    print('============ BOOKBOT ============')
    print(f'Analyzing book found at {where_book}...')
    print('----------- Word Count ----------')
    print(f'Found {num_words} total words')
    print('--------- Character Count -------')
    for shite in sorted_shite:
        print(f'{shite["char"]}: {shite['num']}')
    print('============= END ===============')
    
main()