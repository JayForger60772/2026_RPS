def instructions():
    """Prints instructions"""

    print(""")
    *** Instructions ****

    RPS Instructions go here...!
    
        """)


def string_checker(question, valid_ans):
    while True:

        user_response = input(question)

        for item in valid_ans:
            # check if the user response is a word in the list
            if item == user_response:
                return item

            # check if the user response is the same as
            # the first letter of an item in the list
            elif user_response == item[0]:
                return item

        print(f"Please choose from {valid_ans}")

# Main Routine goes here

yes_no = ("yes", "no")

# ask the user if they want instructions (check they say yes / no)
want_instructions = string_checker("Do you want to see the "
                                   "instructions? ", yes_no)

# Display the instructions if the user wants to see them...
if want_instructions == "yes" :
    instructions()