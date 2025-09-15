def counting_words(book_string) :
    word_list = book_string.split()
    word_counter = len(word_list)
    return word_counter

def character_counter(book_string) :
    lowered_book = book_string.lower()
    counter_dict = {}
    for letter in lowered_book:
        if letter in counter_dict :
            counter_dict[letter] += 1
        else:
            counter_dict[letter] = 1
    return counter_dict

def sort_on(items):
        return items["num"]

def ranking_letters(book_string) : 
    raw_data = character_counter(book_string)
    list_of_dicts = []
    for key in raw_data:
        if key.isalpha():
            list_of_dicts.append({"char": key, "num": raw_data[key]})
    list_of_dicts.sort(reverse=True, key=sort_on)
    return  list_of_dicts
