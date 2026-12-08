# Developed by Thokozani Gama

import math
import numpy as np


"""
Pseudocode:

Defining a vector blueprint class:

    1.  Defining the constructor method to initiate new objects(vectors):
            pass vector_1, vector_2, vector_3 as arguments.
    
    2.  Define dot_product function that takes two vectors as argument:
            Calculate the dot product between two vectors.
            return dot_product_answer.
    
    3.  Define cross_product function that takes two vectors as argument and return cross_product:
            Calculate the cross product between two vectors.
            return cross_product_answer.
    
    4.  Define volume_vectors function that takes three vectors as argument and return volume as an absolute value:
            Call cross_product(vector_2, vector_3) as a vector.
            Calculate volume = vector_1 dot the cross_product(vector_2, vector_3) vector.

"""


# Defining a vector blueprint class
class DOTCROSSPRODUCTS:

    # Defining the constructor method to initiate new objects(vectors)
    def __init__(self, vector_1, vector_2, vector_3):
        self.vector_1 = vector_1
        self.vector_2 = vector_2
        self.vector_3 = vector_3

    # Dot product function that takes two vectors as argument and return dot_product
    def dot_product(self):

        # Dot product calculation
        dot_product_answer = np.dot(self.vector_1, self.vector_2)

        # Return the dot_product_answer
        return dot_product_answer

    # Function that takes two as argument and return cross_product
    def cross_product(self):

        # Calculating the cross product using numpy library
        cross_products = np.cross(self.vector_1, self.vector_2)

        # Returning the cross product
        return cross_products

    # Area enclosed by two vectors
    def area_vectors(self):
        # Calculate the magnitude of the cross product's vector
        area_vector_answer = np.linalg.norm(self.cross_product())

        # Returns Area as an absolute value and round it off to 3 decimal places
        return round(abs(area_vector_answer), 3)

    # Function that takes three vectors as argument and return volume
    def volume_vectors(self):

        # Vector_2 x vector_3
        cross_products = np.cross(self.vector_2, self.vector_3)

        # Calculation of volume = |vector_1 dot ( vector_2 x vector_3)|
        dot_product = np.dot(self.vector_1, cross_products)

        # Returns volume as an absolute value and round it off to 3 decimal places
        return round(abs(dot_product), 3)

    # Angle between two vectors
    def angle_between_vectors(self):
        # Calculate the raw numeric length for each vector individually
        length_1 = np.linalg.norm(self.vector_1)
        length_2 = np.linalg.norm(self.vector_2)

        # Calculate the denominator inside parentheses to enforce the correct math layout
        denominator = length_1 * length_2

        # Prevent division by zero errors if a vector happens to be empty or zero
        if denominator <= 0:
            return f"Opps! The magnitude of your vectors is  less than or equal to 0."

        else:
            # Calculate the division value
            cos_theta = self.dot_product() / denominator

            # Clip values to the [-1.0, 1.0] range to prevent floating-point bugs from crashing math.acos
            cos_theta = max(-1.0, min(1.0, cos_theta))

            # Calculate the final angle in radians
            angle_radians = math.acos(cos_theta)

            # Convert radians to degrees and round to 3 decimal places and print degree sign for clean output
            angle_degrees = math.degrees(angle_radians)
            return f"{round(angle_degrees, 3)}\u00B0"

    def transpose_vector(self):

        transpose = []
        print(f"Suppose vector {self.vector_1} and vector {self.vector_2} ")
        print(f"form a single vector \U0001D42E.")
        print(f"\U0001D42E = {[self.vector_1]}\n {[self.vector_2]}")


        return transpose