# 🐍 Python Practice Tasks

This project contains two Python tasks demonstrating **dictionary
usage** and **list slicing** in Python.

------------------------------------------------------------------------

## 📘 Task 1: Create a Dictionary of Student Marks

### Problem Statement

Write a Python program that:\
1. Creates a dictionary where student names are keys and their marks are
values.\
2. Asks the user to input a student's name.\
3. Retrieves and displays the corresponding marks.\
4. If the student's name is not found, display an appropriate message.

### Code

``` python
# Task 1: Dictionary of Student Marks

# Step 1: Create dictionary
students = {
    "Om": 90,
    "Krish": 85,
    "Yash": 78,
    "Dhruv": 92
}

# Step 2: Ask for student name
name = input("Enter student's name: ")

# Step 3: Check if student exists and display marks
if name in students:
    print(f"{name}'s marks are {students[name]}")
else:
    print(f"Student '{name}' not found in the record.")
```

### Expected Output

If the student exists:

    Enter student's name: Om
    Om's marks are 90

If the student does not exist:

    Enter student's name: Riya
    Student 'Riya' not found in the record.

------------------------------------------------------------------------

## 📘 Task 2: Demonstrate List Slicing

### Problem Statement

Write a Python program that:\
1. Creates a list of numbers from 1 to 10.\
2. Extracts the first five elements from the list.\
3. Reverses these extracted elements.\
4. Prints both the extracted list and the reversed list.

### Code

``` python
# Task 2: List Slicing and Reversing

# Step 1: Create a list from 1 to 10
numbers = list(range(1, 11))

# Step 2: Extract first five elements
extracted_list = numbers[:5]

# Step 3: Reverse the extracted list
reversed_list = extracted_list[::-1]

# Step 4: Print results
print("Extracted List:", extracted_list)
print("Reversed List:", reversed_list)
```

### Expected Output

    Extracted List: [1, 2, 3, 4, 5]
    Reversed List: [5, 4, 3, 2, 1]

------------------------------------------------------------------------

✅ Both tasks demonstrate **basic data structures** in Python ---
dictionaries and lists --- along with input handling and slicing
operations.
