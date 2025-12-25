import sys
from stats import *

def get_book_text(path):
    with open(path) as f:
        return f.read()
 
def main():
    
    if len(sys.argv) == 2:
        path = sys.argv[1]
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book = get_book_text(path)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {words_counter(book)} total words")
    print("--------- Character Count -------")
    for pair in sort_dict(character_counter(book)):
        if pair["name"].isalpha():
            print(f"{pair["name"]}: {pair["num"]}")
        else:
            continue
    print("============= END ===============")

main()
