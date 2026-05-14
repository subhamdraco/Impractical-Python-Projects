"""A Python
script that takes a sentence (string) as input and returns a simple bar chart–
type 
"""

from collections import defaultdict
import pprint

def main(input_text):
    """Function that takes a sentence (string) as input and returns a simple bar chart–
type 
    """

    output_list = list(input_text.lower())

    output_dict_bar = defaultdict(list)

    for char in output_list:
        if char.isalpha():
            output_dict_bar[char].append(char)

    pprint.pprint(output_dict_bar)

if __name__ == "__main__":
    main(input("Enter your text: "))
