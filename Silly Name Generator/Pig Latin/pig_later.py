"""Program that takes a word as input and uses indexing and
slicing to return its Pig Latin equivalent.

Pseudocode
1. Take a word input
2. Slice the first letter
3. Add letter at the end of word.
4. If the word is a vowel add "way" at the end else add "ay"
5. Print the word
"""

def main():
    """Function to create pig latin equivalent of a word
    """

    word = input("Enter a word: ")
    first_letter = word[0]

    if first_letter.lower() in ["a","e","i","o","u"]:
        pig_latin_word = word[1:] + first_letter + "way"
    else:
        pig_latin_word = word[1:] + first_letter + "ay"

    print(f"Pig Latin Equivalent of {word} is: {pig_latin_word}")

if __name__ == "__main__":
    main()
    