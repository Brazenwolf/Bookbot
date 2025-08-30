def get_book_text(filepath):
    with open(filepath) as f:
        book_text = f.read()
    return book_text    

def main():
    filepath = "books/frankenstein.txt"
    book = get_book_text(filepath)
    print(book)

main()