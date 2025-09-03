def word_count(book_text):
    words = book_text.split()
    total_words = len(words)
    return total_words

def count_characters(book_text):
    text_lower = book_text.lower()
    characters = {}
    for ch in text_lower:
        if ch in characters:
            characters[ch] = characters[ch] + 1
        else:
            characters[ch] = 1
    return characters

def sort_on(items):
    return items["num"]

def character_dicts(characters):
    listed_dicts = []
    for x , y in characters.items():
        if x.isalpha():
            listed_dicts.append({"char" : x , "num": y})
    listed_dicts.sort(reverse=True, key=sort_on)
    return listed_dicts


            