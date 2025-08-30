# Python Practice Tasks (Combined)

This project contains two Python tasks combined into a single program with a simple menu:

1. **Task 1:** Calculate Factorial Using a Function  
2. **Task 2:** Perform Math Calculations using the `math` Module  

---

## 🧮 Features

- **Task 1:**  
  - Defines a function `factorial()` that calculates factorial using recursion.  
  - Takes a number as input and returns its factorial.  

- **Task 2:**  
  - Asks the user for a number.  
  - Uses the `math` module to calculate:  
    - Square root of the number  
    - Natural logarithm (log base *e*) of the number  
    - Sine of the number (in radians)  

---

## 📝 Code (main.py)

```python
import math

# ------------------------------
# Task 1: Factorial Function
# ------------------------------
def factorial(n):
    if n < 2:
        return 1
    else:
        return n * factorial(n - 1)

# ------------------------------
# Task 2: Math Module Calculations
# ------------------------------
def math_calculations(num):
    square_root = math.sqrt(num)
    natural_log = math.log(num)
    sine_value = math.sin(num)

    print(f"\nResults for number {num}:")
    print(f"Square root = {square_root}")
    print(f"Natural log (base e) = {natural_log}")
    print(f"Sine (in radians) = {sine_value}")


# ------------------------------
# Main Program with Menu
# ------------------------------
def main():
    print("===== Python Tasks =====")
    print("1. Calculate Factorial")
    print("2. Math Module Calculations")
    choice = input("Enter your choice (1 or 2): ")

    if choice == "1":
        n = int(input("Enter a number to find factorial: "))
        result = factorial(n)
        print(f"The factorial of {n} is: {result}")

    elif choice == "2":
        num = float(input("Enter a number: "))
        if num <= 0:
            print("⚠️ Please enter a positive number (log & sqrt need positive values).")
        else:
            math_calculations(num)

    else:
        print("Invalid choice! Please select 1 or 2.")


if __name__ == "__main__":
    main()
