# CSC110 Homework: Campus Workshop Eligibility Checker (Conditionals)
# Prototype I - Working Draft Solution

def check_gpa_cutoff(class_year, gpa):
    """Checks if a student meets the minimum GPA requirement based on their class year."""
    # Standardize class_year to lowercase so inputs like "senior" or "Senior" both work
    year = class_year.strip().lower()
    
    # Seniors have a slightly lower GPA requirement than other class years
    if year == "senior":
        if gpa >= 2.7:
            # Returns True if the senior meets the 2.7 cutoff
            return True
        else:
            # Returns False if the senior's GPA is below 2.7
            return False
    else:
        # For First-Years, Sophomores, and Juniors, the standard cutoff is 3.0
        if gpa >= 3.0:
            return True
        else:
            return False


def check_eligibility(class_year, gpa, has_prereq):
    """Determines whether a student is Eligible, Waitlisted, or Not Eligible for the workshop."""
    # First, call the helper function to verify if the student passes the GPA requirement
    if not check_gpa_cutoff(class_year, gpa):
        # If the GPA is too low, they are immediately marked as Not Eligible
        return "Not Eligible: Your GPA does not meet the minimum requirement."
    
    # Next, check if they either completed the prerequisite or qualify for a senior exemption
    if has_prereq or class_year.strip().lower() == "senior":
        # Both GPA and course background requirements are satisfied
        return "Eligible: You meet all requirements for the workshop!"
    else:
        # Their GPA is high enough, so they are placed on the waitlist until they finish the prereq
        return "Waitlisted: You meet the GPA cutoff, but are missing the prerequisite course."


def main():
    """Asks the user for their academic info and prints out their eligibility decision."""
    print("Welcome to the Campus Workshop Eligibility Checker!")
    
    # Prompt the user to enter their class year
    year_input = input("What is your class year (First-Year, Sophomore, Junior, Senior)? ")
    # Prompt the user for their GPA and convert the text input into a decimal number (float)
    gpa_input = float(input("What is your current GPA (on a 4.0 scale)? "))
    # Prompt the user about whether they took the prerequisite
    prereq_answer = input("Have you completed the prerequisite course (yes/no)? ")
    
    # Use a conditional to turn the user's text answer ("yes"/"no") into a boolean (True/False)
    if prereq_answer.strip().lower() == "yes" or prereq_answer.strip().lower() == "y":
        prereq_bool = True
    else:
        prereq_bool = False
        
    # Pass the collected user inputs into check_eligibility and store the returned message
    result = check_eligibility(year_input, gpa_input, prereq_bool)
    # Print the final decision to the user
    print("\n--- Eligibility Status ---")
    print(result)


if __name__ == "__main__":
    main()
