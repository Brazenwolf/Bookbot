def get_book_text(filepath):
    with open(filepath) as f:
        book_text = f.read()
    return book_text    

def main():
    filepath = "books/frankenstein.txt"
    book = get_book_text(filepath)
    count = word_count(book)
    print(f"{count} words found in the document")

def word_count(book_text):
    words = book_text.split()
    total_words = len(words)
    return total_words



main()