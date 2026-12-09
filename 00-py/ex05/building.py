import sys
import string

def count_and_print(s: str):
    clen = len(s)
    print("The text contains", clen, "characters")

    nUpper = sum(1 for c in s if c.isupper())
    print(nUpper, "upper letters")

    nLower = sum(1 for c in s if c.islower())
    print(nLower, "lower letters")

    nPunct = sum(1 for c in s if c in string.punctuation)
    print(nPunct, "punctuation marks")

    nSpaces = sum(1 for c in s if c.isspace())
    print(nSpaces, "spaces")

    nDigits = sum(1 for c in s if c.isdigit())
    print(nDigits, "digits")

def main():
    args = sys.argv
    narg = len(args)

    try:
        assert narg <= 2, "too many arguments."

        if (narg < 2):
            print("No arguments")
            return
        count_and_print(args[1])
    except AssertionError as e:
        print(f"AssertionError: {e}")
        

if __name__ == "__main__":
    main()

# TODO: tester.py e gestione input da terminale