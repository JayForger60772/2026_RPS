def int_check(question):
    while True:
        error = "Please enter an integer that is 13 or more."

        # check for infinite mode
        if to_check == "":
            return "infinite"

        try:
            response = int(to_check)

            # checks that the number is more than / equal to 13

            if response < 1:
                print(error)
            else:
                return response

        except ValueError:
            print(error)



# Main Routine Starts here

# initialise game variables

# Instructions

# Ask user for number of rounds / infinite mode
num_rounds = int_check("How many rounds would you like? Push <enter> for infinite mode")

# Game loop starts here

# Game loop ends here

# Game History / Statistics area