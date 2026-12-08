# Developed by Thokozani Gama

import time
import vector_names # Import vector_names file
import number_of_vectors    # Import number_of_vectors file
from dot_and_cross_products import DOTCROSSPRODUCTS  # Import dot_product file
from explain_dot_cross import DotAndCrossProducts
from operations import VECTORS # Import operations file


import pytesseract
# Force the system path initialization before everything else runs
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

import screen_analysis

"""
Pseudocode:

Define main function that will run all the files that return zero to clean the garbage
    Reference number of vectors dealing with, before variable assignment.
    While vectors exists, takes no_of_vectors from the user input.
    Call the vector_names file and assign its vectors to list_of_vectors
    
    Introduce a three condition statements to run my code:
    IF no_of_vectors == 1:
        Call the single_vector function from number_vector file and assign its returned vector.
        Display this vector_1 as vector_names.
        Display the length of a vector as a string.
        Display a negative vector and a unit vector.
        
    
    IF no_of_vectors == 2:
        Call two_vector function from number_vector file and assign its returned vectors
        Call VECTORS class to record data for vectors in constructor method
        Calling DOTCROSSPRODUCTS class to record data for vectors in constructor method
        Display vectors_1 and vector_2 as vector_names.
        Display the difference and sum of vectors.
        Display both dot_product and area enclosed by the vectors.
        Display cross_product and the angle between vectors.
        
    IF no_of_vectors == 3:
        Call the three_vector function from number_vector file and assign its returned vector to vector_1, vector_2, vector_3.
        Calling VECTORS class to record data for vectors in constructor method
        Display vectors_1, vector_2 and vector_3 as vector_names.
        Display volume_answer.

    return zero: To close the garbage and project the source code after running
    
Call main function for execution.

"""

# Main function that execute the code
def main():
    # Flag variables to control the loops
    choice = 'Y'

    # Initial validation loop before running the math
    while choice == 'Y':

        # Override the flag variable to control the loop
        choice = input("\nDo you want to run the matrix calculation? (y/n): ").upper()

        # 3. Validation loop to check if they want to run it again
        while choice != 'Y' and choice != 'N':
            choice = input("choose (y/n): ").upper()

        # START THE CALCULATION
        if choice == 'Y':

            # Referencing the variable before assignment
            no_of_vectors = 0

            # Accept the number of y
            # vectors from the user
            vectors_exist = True  # Solution sentiment
            while vectors_exist:  # Loop to start take number of vectors
                try:
                    no_of_vectors = int(input("\nEnter number of vectors (1 , 2 or 3) to do a calculation for: "))

                    while no_of_vectors != 1 and no_of_vectors != 2 and no_of_vectors != 3:
                        no_of_vectors = int(input("\nEnter 1 or 2 or 3: "))

                    # End the loop if user input is a natural number
                    if no_of_vectors > 0:
                        vectors_exist = False  # Terminate the loop if the input is true

                    # Guide the user to insert a natural number
                    else:
                        print("Enter a natural number: ")
                except ValueError:
                    print("Please enter a natural number of vectors")

            # Call the vector_names file and assign its vectors to list_of_vectors
            list_of_vector_names = vector_names.vector_names(no_of_vectors)

            # Three conditions to run my code
            if no_of_vectors == 1:

                # Calling single vector function and assigning its return data
                vector_1 = number_of_vectors.single_vector(list_of_vector_names)
                # Change the list of integers into the list of strings
                vector = [str(element) for element in vector_1]
                # Calling VECTORS class to record data for a vector in constructor method
                vectors = VECTORS(list_of_vector_names, vector_1, 0, 0)

                # Display the string vector by joining its elements
                print(f"{list_of_vector_names[0]} = <{", ".join(vector)}>")
                # Display the length of a vector as a string
                print(f"Length of {list_of_vector_names[0]} = {vectors.vector_length()}")
                print(f"Negative vector of {list_of_vector_names[0]} = {vectors.negative_vector()}")
                print(f"Unit vector of {list_of_vector_names[0]} = {vectors.unit_vector()}")
                screen_analysis.start_complete_analysis()

            elif no_of_vectors == 2:

                # Calling two vectors function and assigning its return data
                vector_1, vector_2 = number_of_vectors.two_vectors(list_of_vector_names)
                # Calling VECTORS class to record data for vectors in constructor method
                vectors = VECTORS(list_of_vector_names, vector_1, vector_2, 0)
                # Calling DOTCROSSPRODUCTS class to record data for vectors in constructor method
                dot_cross = DOTCROSSPRODUCTS(vector_1, vector_2, 0)
                dot_cross_explained = DotAndCrossProducts(list_of_vector_names, vector_1, vector_2, 0)

                # Cleaned up formatting using direct list indexing
                vectors.subtraction_vectors()
                vectors.addition_vectors()

                dot_cross_explained.explain_dot()

                dot_cross_explained.explain_cross()

                dot_cross_explained.explain_area()

                print(
                    f"\nAngle between {list_of_vector_names[0]} and {list_of_vector_names[1]} = "
                    f"{dot_cross.angle_between_vectors()}")

            elif no_of_vectors == 3:

                # Calling VECTORS class to record data for vectors in constructor method
                vector_1, vector_2, vector_3 = number_of_vectors.three_vectors(list_of_vector_names)
                # Calling DOTCROSSPRODUCTS class to record data for vectors in constructor method
                dot_cross = DOTCROSSPRODUCTS(vector_1, vector_2, vector_3)

                # Display that data of vectors
                print(f"{list_of_vector_names[0]} = {vector_1}")
                print(f"{list_of_vector_names[1]} = {vector_2}")
                print(f"{list_of_vector_names[2]} = {vector_3}")

                print(f"\nVolume: {dot_cross.volume_vectors()}")

        # TERMINATE THE CALCULATION
        else:
            print("Thank you bye!")
            time.sleep(2)  # Pauses execution for exactly 2 seconds before exiting

    # Return zero after main function execution to clean the garbage

    return 0

# Run main function
if __name__ == "__main__":
    main()