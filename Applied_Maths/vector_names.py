# Developed by Thokozani Gama

"""
Pseudocode:

Initialize a list vector on the module

Define vector_names function that takes no_of_vectors as an argument and fills module list vector with user input names and return the vector:
    For each iteration inside no_of_vector, next_name is True.
    While next_name is True, take user input name.
    return module list vector filled with user input names:

"""


# Function that fills in the elements for each vector component [i, j ,k ]
def fill_components():

    # Constants for nonmutable tuples
    VECTOR_COMPONENTS = ('i', 'j', 'k')  # Vector structure
    # User interface guidance to insert each vector_name element
    STRUCTURAL_USER_INPUT = "\nEnter values for vector components i, j and k: Hint! Enter one value then press enter.\n"
    # Initialize component vector
    components = []

    # A loop that adds component values for each vector
    for num1 in range(len(VECTOR_COMPONENTS)):

        # Loop accumulator that for vector components input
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

# Function that takes no_of_vectors as an argument and fills module list vector with user input names and return the vector
def vector_names(no_of_vectors): # Takes number of vectors as argument

    # Initialize a list containing vectors names
    vectors = []

    for num in range (no_of_vectors):   # Loop number of vectors to add each vector name
        next_name = True  # Sentiment that controls the while loop below
        while next_name:  # While loop that makes sure the user type a correct vector name
            try:
                # The vector must be denoted by caps A - Z
                default_vectors0 = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M']
                default_vectors1 = ['N', 'O', 'P', 'Q','R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
                default_vectors = default_vectors0 + default_vectors1   # Vector addition

                # Put vector name to caps by default
                vector_name = input(f"\nEnter the name for vector{num + 1}. Vector is denoted by cap A - Z: ").upper()
                if vector_name in default_vectors and vector_name not in vectors:
                    vectors.append(vector_name) # Add each vector_name to vectors list
                    next_name = False  # Ends the loop

                elif vector_name in vectors:
                    print(f"{vector_name} already exists")
                else:
                    print("Vector is denoted by a capital letter A to Z. ")
            except ValueError:
                next_name = next_name # Continues the loop

        # fill_components()

    # Return vector names
    return vectors

