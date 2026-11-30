# **CSC110 In-Class Activity (Prototype I): Tracing & Debugging Functions**

# **Part 1: Brief Instructor Outline (20–25 Minutes)**

- **Step 1: Setup & Pair Work (2 mins):**   
  - Put students into pairs and distribute this worksheet along with the companion Python file (`activity_functions.py`). Ask students to only read and observe the code in `activity_functions.py` without running it for the first 5 minutes so they trace the code by hand first.  
- **Step 2: Hand-Tracing & Prediction (5 mins):**   
  - Students read the three code snippets on the worksheet, trace the variables step by step on paper, write down their predicted output or error, and explain why it happens.  
- **Step 3: Run & Fix in Thonny (5 mins):**   
  - Students open `activity_functions.py` in Thonny, uncomment and run each exercise one by one to check their predictions, and edit the code to fix the bugs.  
- **Step 4: Whole-Class Wrap-Up (5 mins):**   
  - Review the three key takeaways together as a class (`print()` vs. `return`, local variable scope, and function execution order).

# **Part 2: Student Worksheet — Spot the Bug & Predict the Output**

*Instructions for Students: Work with your partner. Do NOT run the code on your computer yet\! Read each snippet carefully, trace what Python does line by line, and answer the questions below. Once you finish all three exercises on paper, run `activity_functions.py` in Thonny to test and fix the code.*

## **Exercise 1: `print()` vs. `return`**

**Open `activity_functions.py` and look at `get_discounted_price` / `run_exercise_1` to answer the questions below:**

* **Question 1:** What happens when Python runs `total = get_discounted_price(100) + 5`? Why does this happen?  
  * *Your prediction:* \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
* **Question 2:** How would you fix `get_discounted_price` so `total` equals `85.0`?  
  * *Your fix:* \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## **Exercise 2: Variable Scope & Function Calls**

**Open `activity_functions.py` and look at `add_bonus` / `run_exercise_2` to answer the questions below:**

* **Question 1:** What value gets printed at the end (`85` or `95`)? Explain why.  
  * *Your prediction:* \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
* **Question 2:** What two changes do you need to make (one inside the function, one at the function call) so `my_score` updates to `95`?  
  * *Your fix:* \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

## **Exercise 3: Order of Execution**

**Open `activity_functions.py` and look at `step_one` / `step_two` / `run_exercise_3` to answer the questions below:**

* **Question 1:** Without running the code, write down the exact lines printed to the console in order:  
  * Line 1: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
  * Line 2: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
  * Line 3: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
  * Line 4: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
  * Line 5: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_  
* **Question 2:** Why doesn't Python print `"A"` first even though `step_one` is at the top of the file?  
  * *Your explanation:* \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

