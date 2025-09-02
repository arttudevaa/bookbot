from sys import argv
from stats import get_num_words, create_character_dict, sort_character_dict

def get_book_text(path_to_book):
    with open(path_to_book) as f:
        file_contents = f.read()
    return file_contents


def main():
    if len(argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        exit(1)
    book = argv[1]
    contents = get_book_text(book)

    word_count = get_num_words(contents)
    c_dict = create_character_dict(contents)
    sorted_dict = sort_character_dict(c_dict)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for char_dict in sorted_dict:
        print(f"{char_dict['char']}: {char_dict['num']}")

if __name__ == "__main__":
    main()
