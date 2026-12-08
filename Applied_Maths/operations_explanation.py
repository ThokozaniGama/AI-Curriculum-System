# Developed by Thokozani Gama
from operations import VECTORS


def print_hyperlink(text, url):
    # Uses OSC 8 escape sequences to hide the URL under the text
    print(f"\033]8;;{url}\033\\{text}\033]8;;\033\\")


# Blueprint that explains how operations are done
class EXPLANATION:

    def __int__(self,list_of_vector_names, vector_1, vector_2, vector_3):
        self.list_of_vector_names = list_of_vector_names
        self.vector_1 = vector_1
        self.vector_2 = vector_2
        self.vector_3 = vector_3

    def difference_explanation(self):

        print(f"{"\nDifference:^10"}")
        print(f"Answer: {self.list_of_vector_names[0]} - {self.list_of_vector_names[0]} = 6")

    # Define length
    def length_explanation(self):
        current_length = VECTORS.vector_length()

        print("\nExplanation:..........")
        print("\nLength of a vector is a distance from the origin to the components direction.")
        print("Algebraic method to find a length of a vector components is found ",
              + print_hyperlink("by", "pythagoras theorem"))
