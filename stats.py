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