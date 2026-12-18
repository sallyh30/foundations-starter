# CSC110 In-Class Activity: Tracing & Debugging Functions
# Companion Python File for Thonny
# Instructions: Complete the paper worksheet FIRST before uncommenting and running the exercises below!

# ==========================================
# Exercise 1: print() vs. return
# ==========================================
def get_discounted_price(price):
    discounted = price * 0.8
    print(discounted)

def run_exercise_1():
    print("--- Running Exercise 1 ---")
    total = get_discounted_price(100) + 5
    print("Final total:", total)


# ==========================================
# Exercise 2: Variable Scope & Function Calls
# ==========================================
def add_bonus(score):
    score = score + 10

def run_exercise_2():
    print("--- Running Exercise 2 ---")
    my_score = 85
    add_bonus(my_score)
    print("My new score is:", my_score)


# ==========================================
# Exercise 3: Order of Execution
# ==========================================
def step_one(x):
    print("A")
    return x + 1

def step_two(y):
    print("B")
    result = step_one(y) * 2
    print("C")
    return result

def run_exercise_3():
    print("--- Running Exercise 3 ---")
    print("Start")
    ans = step_two(3)
    print("End:", ans)


# ==========================================
# Main: Uncomment ONE exercise at a time to test in Thonny
# ==========================================
def main():
    # Step 1: Uncomment the line below to test Exercise 1 (and fix the bug above!)
    # run_exercise_1()

    # Step 2: Uncomment the line below to test Exercise 2 (and fix the bug above!)
    # run_exercise_2()

    # Step 3: Uncomment the line below to check your trace for Exercise 3
    #run_exercise_3()


if __name__ == "__main__":
    main()
