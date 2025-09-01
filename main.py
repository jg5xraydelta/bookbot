from stats import get_num_words, get_chars_dict, sort_chars_list
import sys

if len(sys.argv)!=2:
   print("Usage: python3 main.py <path_to_book>")
   print("Need <path_to_book> arguement")
   sys.exit(1)

def main():
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    chars_dict = get_chars_dict(text)
    chars_list = sort_chars_list(chars_dict)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for dict in chars_list:
        if dict["char"].isalpha():
            print(str(dict["char"]) + ": " + str(dict["num"]))
    print("============= END ===============")

def get_book_text(path):
    with open(path) as f:
        return f.read()


main()
