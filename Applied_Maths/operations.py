# Developed by Thokozani Gama

import numpy as np

"""
Pseudocode:

Defining a vector blueprint class:
    Defining the constructor method to initiate new objects(vectors):
        Takes vector_1, vector_2, and vector_3 as arguments.

    Defining the methods for object behavior.
    1. addition() method: # Summation of vectors:
        Calculates and returns the sum of vectors.

    2. subtraction() method: # Difference between vectors:
        Calculates and returns the difference between vectors.
        
    3. Define length of a vector method that returns the length as an answer:
        Initialize a vector.
        Looping through all the vector_1 elements and square them.
        Calculate the square root of the sum of squared elements.
        Add the result to a vector.
        Return neg_vector as length as an absolute value.
        
    4. Define negative vector as a method that returns negative vector:
        Initialize -1 as a scalar constant.
        Loop through the vector elements and multiply them by a scalar constant.
        return a negative vector.
        
    5. Define unit vector as a method that returns unit vector:
        Call vector_length method internally.
        Format each element / vector_length for each element of a vector.
        return a unit vector.

"""


# Defining a vector blueprint class
class VECTORS:

    # Defining the constructor method to initiate new objects(vectors)
    def __init__(self, list_of_vector_names, vector_1, vector_2, vector_3):
        self.vector_1 = vector_1
        self.vector_2 = vector_2
        self.vector_3 = vector_3
        self.list_of_vector_names = list_of_vector_names


    # Defining the methods for object behavior
    # Vector addition method
    def subtraction_vectors(self): # Differences in vectors

        print("________________________________________________________________________________________________________")
        # Difference calculation and explanation
        print(f"{"\nDifference":}")
        print(f"Answer: {self.list_of_vector_names[1]} - {self.list_of_vector_names[0]} ="
              f" <{self.vector_2[0] - self.vector_1[0]}, {self.vector_2[1] - self.vector_1[1]},"
              f" {self.vector_2[2] - self.vector_1[2]}>\n")

        for vector in self.vector_1, self.vector_2:
            print(vector)

        print(f"= {np.array(self.vector_2)} - {np.array(self.vector_1)}")

        print(f"= <{self.vector_2[0]} \u2212 {self.vector_1[0]},"  # Used a minus sign Unicode
              f" {self.vector_2[1]} \u2212 {self.vector_1[1]},"
              f" {self.vector_2[2]} \u2212 {self.vector_1[2]}>")

        print(f"= <{self.vector_2[0] - self.vector_1[0]},"
              f" {self.vector_2[1] - self.vector_1[1]},"
              f" {self.vector_2[2] - self.vector_1[2]}>\n")

        print("________________________________________________________________________________________________________")


    # Subtraction of vectors returns the difference between vectors
    def addition_vectors(self):

        # Addition calculation and explanation
        print(f"{"\nAddition"}")
        print(f"Answer: {self.list_of_vector_names[0]} \u002B {self.list_of_vector_names[1]} ="
              f" <{self.vector_1[0] + self.vector_2[0]}, {self.vector_1[1] + self.vector_2[1]},"
              f" {self.vector_1[2] + self.vector_2[2]}>\n")

        for vector in self.vector_1, self.vector_2:
            print(vector)

        print(f"= {np.array(self.vector_1)} + {np.array(self.vector_2)}")

        print(f"= <{self.vector_1[0]} \u002B {self.vector_2[0]},"   # Used a minus sign Unicode
              f" {self.vector_1[1]} \u002B {self.vector_2[1]},"
              f" {self.vector_1[2]} \u002B {self.vector_2[2]}>")

        print(f"= <{self.vector_1[0] + self.vector_2[0]},"
              f" {self.vector_1[1] + self.vector_2[1]},"
              f" {self.vector_1[2] + self.vector_2[2]}>\n")

        print("________________________________________________________________________________________________________")


    # Length of a vector method that returns the length as an answer
    def vector_length(self):

        # The sum accumulator
        sum_of_squared = 0

        # Looping through all the vector elements
        for element in self.vector_1:   # Loop through all vector elements
            element_squared = element ** 2  # Squaring the element
            sum_of_squared += element_squared

        # Format square root of sum_of_squared elements using Unicode square root symbol (√)
        vector_length = f"\u221A{sum_of_squared}"
        return vector_length


    # Negative vector
    def negative_vector(self):

        scalar = -1 # -1 is constant scalar
        neg_vector = [] # Negative vector

        # Loop through every vector element to multiply it by constant scalar
        for element in self.vector_1:
            new_element = element * scalar  # Multiply each element by constant scalar
            neg_vector.append(new_element)  # Add new element to negative vector

        # Convert each number to a string using a proper list comprehension
        a = [str(element) for element in neg_vector]

        # Swapped internal quotes to single quotes to avoid string conflict
        return f"<{', '.join(a)}>"  # Return the negative vector


    # Unit vector with exact radical strings
    def unit_vector(self):
        # Call vector_length internal method
        vector_length = self.vector_length()

        # Divide each element by a vector_length
        unit_vector_exact = [f"{element}/{vector_length}" for element in self.vector_1]

        return f"<{", ".join(unit_vector_exact)}>"