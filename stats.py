def get_book_text()->str:
    with open("books/frankenstein.txt") as f:
        file_contents=f.read()
        return (file_contents)


def word_count()->int:
    words=[]
    words=get_book_text().split()
    num_words=(len(words))
    return num_words


def character_count()->dict[str, int]:
    count={}
    lowercase=get_book_text().lower()
    for character in lowercase:
        if character in count:
            count[character]+=1
        else:
            count[character]=1
    return count


def sort_on(character_count: tuple[str, int])->int:
    return character_count[1]


def chars_dict_to_sorted_list(character_count: dict[str, int])->list[tuple[str, int]]:
    sorted_list=[]
    for character in character_count:
        count=character_count[character]
        sorted_list.append((character, count))

    sorted_list=sorted(sorted_list, key=sort_on, reverse=True)
    return sorted_list
