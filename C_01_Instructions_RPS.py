# Check that users have entered a valid
# option based on a list
def string_checker(question, valid_ans=("yes," "no")):

    error = f"Please enter a valid option from the following list: {valid_ans}"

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
want_instructions = string_checker("Do you want to read the instruictions? ")


# checks users enter yes (y) or no (n)
if want_instructions == "yes":
    instruction()

print("program continues")