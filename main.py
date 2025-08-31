import sys
from stats import get_book_text, get_num_words, get_num_characters, sort_on

def get_book_text(filepath):
    with open(filepath, 'r', encoding='utf-8') as file:
        return file.read()

def main():

    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    print("============ BOOKBOT ============")
    book_path = sys.argv[1]
    print(f"Analyzing book found at {book_path}...")
    book_text = get_book_text(book_path)

    word_count = get_num_words(book_text)
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")

    print("-------- Character Count --------")
    char_counts = get_num_characters(book_text)
    sort_on(char_counts)

    print("============= END ===============")

if __name__ == '__main__':
    main()
