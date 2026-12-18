# CSC110 Homework: Campus Workshop Eligibility Checker (Conditionals)
# Starter Code

def check_gpa_cutoff(class_year, gpa):
    """
    TODO: Write a docstring explaining what this helper function checks
    and what boolean value (True or False) it returns.
    """
    # TODO: Return True if the student meets the GPA requirement:
    # - Seniors need a GPA of at least 2.7
    # - All other class years ("First-Year", "Sophomore", "Junior") need at least 3.0
    # Otherwise, return False.
    pass


def check_eligibility(class_year, gpa, has_prereq):
    """
    TODO: Write a docstring describing the parameters, what this function does,
    and what status string it returns.
    """
    # TODO: Use conditionals (if/elif/else) and your helper function above to return:
    # 1. "Not Eligible" (with a short reason) if they do not meet the GPA cutoff.
    # 2. "Eligible" (with a short reason) if they meet the GPA cutoff AND (have the prereq OR are a Senior).
    # 3. "Waitlisted" (with a short reason) if they meet the GPA cutoff but are missing the prereq.
    pass


def main():
    """Prompts the user for their information and prints their workshop eligibility."""
    print("Welcome to the Campus Workshop Eligibility Checker!")
    
    # Ask the user for their class year, GPA, and prerequisite status
    # Convert the yes/no string input into a True/False boolean    
    # Call check_eligibility with the user's inputs and display the result


if __name__ == "__main__":
    main()
