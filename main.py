def get_book_text(filepath):
    with open(filepath) as f:
        book_text = f.read()
    return book_text    

def main():
    import sys
    expected_args = 2
    if len(sys.argv) < (expected_args):
        print(f"Usage: python3 {sys.argv[0]} <path_to_book>")
        sys.exit(1)
    filepath = sys.argv[1] 
    book = get_book_text(filepath)
    from stats import word_count
    count = word_count(book)
    from stats import count_characters
    from stats import character_dicts
    character_totals = count_characters(book)
    sorted_dicts = character_dicts(character_totals)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words" )
    print("--------- Character Count -------")
    for item in sorted_dicts:
        char = item["char"]
        num = item["num"]
        print(f"{char}: {num}")
    print("============= END ===============")    





main()