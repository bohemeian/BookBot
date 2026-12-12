def word_count(text:str)->int:
    words=text.split()
    num_words=len(words)
    return num_words

def character_count(text:str)->dict[str, int]:
    count={}
    lowercase=text.lower()
    for character in lowercase:
        count[character]=count.get(character,0)+1
        #the above line actually takes the place of the below 'if' statement. By looking at the count dictonary, if the character is not there, it get the (character,0) write out and then one is added.
        #if character in count:
            #count[character]+=1
        #else:
            #count[character]=1
    return count

def sort_on(character_count: tuple[str, int])->int:
    return character_count[1]

def chars_dict_to_sorted_list(character_count: dict[str, int])->list[tuple[str, int]]:
    character_list=[]
    for character in character_count:
        count=character_count[character]
        character_list.append((character, count))
    return sorted(character_list, key=sort_on, reverse=True)
