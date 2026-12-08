# Developed by Thokozani Gama

import numpy as np # Package for maths library

"""
Pseudocode:

Initialize static constants as tuples.
    VECTOR_COMPONENTS = ('i', 'j', 'k')  # Vector structure.
    STRUCTURAL_USER_INPUT: Prompts user for i, j, k components.
    
Define fill_components function that fills in the elements for each vector component [i, j ,k ]:
    Try for loop to add user input for each VECTOR_COMPONENTS While next input is True.
    return VECTOR_COMPONENTS values.
    
Define single_vector function that creates and return a single vector:
    Display the prompt message STRUCTURAL_USER_INPUT.
    While next element is True call fill_components.
    return vector filled with VECTOR_COMPONENTS' values.
    
Define two_vector function that creates and return two vectors: 
    Display the prompt message STRUCTURAL_USER_INPUT.
    While next element is True call fill_components to fill each vector.
    return two vectors filled with VECTOR_COMPONENTS' values.
    
Define three_vector function that creates and return three vectors: 
    Display the prompt message STRUCTURAL_USER_INPUT.
    While next element is True call fill_components to fill each vector.
    return three vectors filled with VECTOR_COMPONENTS' values.

"""

# Constants for nonmutable tuples
VECTOR_COMPONENTS = ('i', 'j', 'k')  # Vector structure
# User interface guidance to insert each vector_name element
STRUCTURAL_USER_INPUT = "\nEnter values for vector components i, j and k: Hint! Enter one value then press enter.\n"


# Function that fills in the elements for each vector component [i, j ,k ]
def fill_components():

    # Initialize component vector
    components = []

    # A loop that adds component values for each vector
    for num1 in range(len(VECTOR_COMPONENTS)):

        # Loop accumulator for vector components input
        loop_accumulator = num1
        while loop_accumulator == num1:   # While clause that controls the condition loop
            try:
                # Get input and strip any accidental whitespace
                val = int(input(f"Enter {VECTOR_COMPONENTS[num1]}: ").strip())
                components.append(val)
                loop_accumulator += 1
            except ValueError:
                print(f"Enter an integer for {VECTOR_COMPONENTS[num1]}: ")

    # Returns values of i, j, k
    return components[0], components[1], components[2]


# Function that creates and return a single vector
def single_vector(list_of_vector_names):

    # Prompts user for i, j, k components and returns them as a tuple.
    print(STRUCTURAL_USER_INPUT)
    vector_1 = []

    next_element = True  # Next element loop controller
    # Controlled structure
    while next_element:
        try:
            # Loop within vector to get each vectors
            for num in range(len(list_of_vector_names)):

                # Calling fill_components function to fill in the elements
                i, j, k = fill_components()

                # Condition statements that create and display vector as an array using numpy library
                if num == 0:
                    vector_1 = np.array([i, j, k])
                    # Display vector_1
                    print(f"\n{list_of_vector_names[num]}\t {i} \t {j} \t {k}\n")

            # Finish executing the loop after success
            next_element = False

        except Exception as e:
            print(f"Can't function to record the vectors! Error:{e}.")
            next_element = False

    return vector_1


# Function that create and return two vectors
def two_vectors(list_of_vector_names):
    # Display user interface guidance
    print(STRUCTURAL_USER_INPUT)
    # Vectors that will contain components
    vector_1 = []
    vector_2 = []

    next_element = True  # Next element loop controller
    # Controlled structure
    while next_element:
        try:
            # Loop within vector to get each vectors
            for num in range(len(list_of_vector_names)):

                # Calling fill_components function to fill in the elements
                i, j, k = fill_components()

                # Condition statements that create and display vectors as arrays using numpy library
                if num == 0:
                    vector_1 = np.array([i, j, k])
                    # Display vector_1
                    print(f"\n{list_of_vector_names[num]}\t {i} \t {j} \t {k}\n")
                elif num == len(list_of_vector_names) - 1:
                    vector_2 = np.array([i, j, k])
                    # Display vector_2
                    print(f"\n{list_of_vector_names[num]}\t {i} \t {j} \t {k}\n")

            # Finish executing the loop after success
            next_element = False
        except Exception as e:
            print(f"Can't function to record the vectors! Error:{e}.")
            next_element = False

    return vector_1, vector_2


# Function that creates and return three vectors:
def three_vectors(list_of_vector_names):

    # Display user interface guidance
    print(STRUCTURAL_USER_INPUT)

    # Initialize vectors
    vector_1 = []
    vector_2 = []
    vector_3 = []

    next_element = True  # Next element loop controller
    # Controlled structure
    while next_element:
        try:
            # Loop within vectors to get each vector
            for num in range(len(list_of_vector_names)):

                # Calling fill_components function to fill in the elements
                i, j, k = fill_components()

                # Condition statements that create and display vectors as arrays using numpy library
                if num == 0:
                    vector_1 = np.array([i, j, k])

                elif num == 1:
                    vector_2 = np.array([i, j, k])

                else:
                    vector_3 = np.array([i, j, k])

                # Display the vectors' data
                print(f"\n{list_of_vector_names[num]}\t {i} \t {j} \t {k}\n")

            next_element = False    # Terminates the loop after total articulation

        except Exception as e:
            print(f"Can't function to record the vectors! Error:{e}.")
            next_element = False

    return vector_1, vector_2, vector_3