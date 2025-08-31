def get_book_text(filepath):
    with open(filepath) as f:
        book_text = f.read()
    return book_text    

def main():
    filepath = "books/frankenstein.txt"
    book = get_book_text(filepath)
    from stats import word_count
    count = word_count(book)
    print(f"{count} words found in the document")





main()