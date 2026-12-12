import sys
from stats import word_count, character_count, chars_dict_to_sorted_list

if len(sys.argv)<2:
    print(f"Usage: python3 main.py <path_to_book>")
    sys.exit(1) #Stop with an error

#arguments
path_to_book=sys.argv[1]

def get_book_text(path:str)->str:
    with open(path) as f:
        return f.read()


def print_report(path_to_book,num_words,sorted_characters):
    header: str=f"""============ BOOKBOT ============
Analyzing book found at {path_to_book}...
----------- Word Count ----------
Found {num_words} total words
--------- Character Count -------"""
    footer: str="============= END ==============="
    print(header)
    for letter, count in sorted_characters:
        if letter[0].isalpha():
            print(f"{letter}: {count}")
        else:
            continue
    print(footer)


def main():
    #best to put the sys.argv stuff in the function that calls for it. That way it won't run when not needed.
    if len(sys.argv)<2:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1) #Stop with an error

    #arguments
    path_to_book=sys.argv[1]
    #"books/frankenstein.txt" ##this is the old hardcoded command for most of the bootdev lesson.
    text=get_book_text(path_to_book)
    num_words=word_count(text)
    char_counts=character_count(text)
    sorted_charcters=chars_dict_to_sorted_list(char_counts)
    print_report(path_to_book, num_words, sorted_charcters)
    
main()