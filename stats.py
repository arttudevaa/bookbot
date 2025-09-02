def get_num_words(string):
    return len(string.split())

def create_character_dict(string):
    character_dict = {}
    for c in string.lower():
        if c not in character_dict:
            character_dict[c] = 0
        character_dict[c] += 1
    return character_dict

def sort_on_num(items):
    return items["num"]

def sort_character_dict(character_dict):
    characters = []
    for k, v in character_dict.items():
        if k.isalpha():
            characters.append({"char": k, "num": v})

    characters.sort(reverse=True, key=sort_on_num)
    return characters

