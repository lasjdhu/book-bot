import sys
from stats import get_num_words, get_num_characters, chars_dict_to_sorted_list


def get_book_text(path: str) -> str:
    with open(path) as f:
        file_contents = f.read()

    return file_contents


def print_report(
    path: str, num_words: int, sorted_num_characters: list[tuple[str, int]]
) -> None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for i in sorted_num_characters:
        if str.isalpha(i[0]):
            print(f"{i[0]}: {i[1]}")
    print("============= END ===============")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    txt = get_book_text(sys.argv[1])
    num_words = get_num_words(txt)
    num_characters = get_num_characters(txt)
    sorted_num_characters = chars_dict_to_sorted_list(num_characters)

    print_report("books/frankenstein.txt", num_words, sorted_num_characters)


main()
