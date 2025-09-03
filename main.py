def get_book_text(filepath):
    with open(filepath) as f:
        book_text = f.read()
    return book_text    

def main():
    filepath = "books/frankenstein.txt"
    book = get_book_text(filepath)
    from stats import word_count
    count = word_count(book)
    from stats import count_characters
    from stats import character_dicts
    character_totals = count_characters(book)
    sorted_dicts = character_dicts(character_totals)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words" )
    print("--------- Character Count -------")
    for item in sorted_dicts:
        char = item["char"]
        num = item["num"]
        print(f"{char}: {num}")
    print("============= END ===============")    





main()