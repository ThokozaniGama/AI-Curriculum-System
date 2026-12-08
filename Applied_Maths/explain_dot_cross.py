# Define by Thokozani Gama
from dot_and_cross_products import DOTCROSSPRODUCTS

"""
Pseudocode:

"""
class DotAndCrossProducts:

    def __init__(self, list_of_vector_names, vector_1, vector_2, vector_3):
        self.list_of_vector_names = list_of_vector_names
        self.vector_1 = vector_1
        self.vector_2 = vector_2
        self.vector_3 = vector_3

        self.dot_cross_2v = DOTCROSSPRODUCTS(self.vector_1, self.vector_2, 0)
        self.cross = DOTCROSSPRODUCTS(self.vector_1, self.vector_2, 0)

    def explain_dot(self):

        print(f"\n{"Dot product"}")
        print(f"Answer: {self.list_of_vector_names[0]} \u2022 {self.list_of_vector_names[1]} ="
              f" {self.dot_cross_2v.dot_product()}\n")

        for vector in self.vector_1, self.vector_2:
            print(vector)

        # Create a list of strings
        terms = [f"({self.vector_1[i]} \u00D7 {self.vector_2[i]})" for i in range(len(self.vector_1))]

        # Join them together
        print(f"= {" + ".join(terms)}")


        # Calculate the multiplication outcome for each bracket pair in a list
        bracket_results = [str(v1 * v2) for v1, v2 in zip(self.vector_1, self.vector_2)]  # zip() pairs two elements together

        # Join the results with " + "
        print(f"= {" + ".join(bracket_results)})")

        # Calculate the final total sum
        total_sum = sum(v1 * v2 for v1, v2 in zip(self.vector_1, self.vector_2))

        # Print the final layout
        print(f"= {total_sum}")
        print("________________________________________________________________________________________________________")

    def explain_cross(self):

        print(f"\n{"Cross product"}")
        print(f"Answer: {self.list_of_vector_names[0]} \u00d7 {self.list_of_vector_names[1]} ="
              f" {self.dot_cross_2v.cross_product()}\n")

        for vector in self.vector_1, self.vector_2:
            print(vector)

        # Assign all the list elements for a simple and short calculations
        name1 = self.list_of_vector_names[0]
        name2 = self.list_of_vector_names[1]
        term1 = self.vector_1[0]
        term2 = self.vector_1[1]
        term3 = self.vector_1[2]
        term4 = self.vector_2[0]
        term5 = self.vector_2[1]
        term6 = self.vector_2[2]

        # î〈(Aⱼ * Bₖ) - (Aₖ * Bⱼ)〉 - ĵ〈(Aᵢ * Bₖ) - (Aₖ * Bᵢ)〉 + k̂〈(Aᵢ * Bⱼ) - (Aⱼ * Bᵢ)〉
        print(f"= i\u0302\u2329({name1}\u2C7C * {name2}\u2096) - ({name1}\u2096 * {name2}\u2C7C)\u232A"
              f" - j\u0302\u2329({name1}\u1D62 * {name2}\u2096) - ({name1}\u2096 * {name2}\u1D62)\u232A"
              f" + k\u0302\u2329({name1}\u1D62 * {name2}\u2C7C) - ({name1}\u2C7C * {name2}\u1D62)\u232A")


        print(f"\n= i\u0302\u2329({term2} * {term6}) - ({term3} * {term5})\u232A"
              f" - j\u0302\u2329({term1} * {term6}) - ({term3} * {term4})\u232A"
              f" + k\u0302\u2329({term1} * {term5}) - ({term2} * {term4})\u232A")

        print(f"\n= i\u0302\u2329({term2 * term6}) - ({term3 * term5})\u232A"
              f" - j\u0302\u2329({term1 * term6}) - ({term3 * term4})\u232A"
              f" + k\u0302\u2329({term1 * term5}) - ({term2 * term4})\u232A")

        print(f"\n= i\u0302\u2329({term2 * term6 - term3 * term5})\u232A"
              f" - j\u0302\u2329({term1 * term6 - term3 * term4})\u232A"
              f" + k\u0302\u2329({term1 * term5 - term2 * term4})\u232A")

        print(f"\n= <{term2 * term6 - term3 * term5},"
              f" {-1 * (term1 * term6 - term3 * term4)},"
              f" {term1 * term5 - term2 * term4}>")

        print("________________________________________________________________________________________________________")

    def explain_area(self):

        # Assign all the list elements for a simple and short calculations
        name1 = self.list_of_vector_names[0]
        name2 = self.list_of_vector_names[1]

        # The sum accumulator
        sum_of_squared = 0

        # Looping through all the vector elements
        for element in self.cross.cross_product():  # Loop through all vector elements
            element_squared = element ** 2  # Squaring the element
            sum_of_squared += element_squared


        # Format square root of sum_of_squared elements using Unicode square root symbol (√)
        print(f"\nArea enclosed by {name1} and {name2} = \u221A{sum_of_squared}")

        print("\nArea is the absolute value of the length of the dot product.\nTo find the Area enclosed "
             f"by {name1} and {name2} you need to find the dot product first.\nThen denote the dot product"
              " as new vector and find its length from the system ")

        print("________________________________________________________________________________________________________")