from stats import count_words, count_characters, sorting
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)


def main():
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = count_words(text)
    num_char = count_characters(text)
    sorted_list = sorting(num_char)


    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")

    for item in sorted_list:
        if not item["char"].isalpha():
            continue
        print(f"{item['char']}: {item['num']}")

    print("============= END ===============")

# Function that converts a file to a string
def get_book_text(path):
    with open(path) as f:
        return f.read()


print(sys.argv)
main()