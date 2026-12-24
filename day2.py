a = 10
b = 5

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Remainder:", a % b)
print("Power:", a ** b)


#Comparison Operators
x = 20
y = 10

print("\nComparison Operators")
print("Equal:", x == y)
print("Not Equal:", x != y)
print("Greater:", x > y)
print("Less:", x < y)
print("Greater or Equal:", x >= y)
print("Less or Equal:", x <= y)


# 3. Logical Operators
age = 22

print("\nLogical Operators")
print(age > 18 and age < 30)
print(age < 18 or age > 20)
print(not(age > 18))


# 4. Even or Odd
number = int(input("\nEnter a number: "))

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 5. Positive, Negative or Zero
number = int(input("\nEnter a number: "))

if number > 0:
    print("Positive Number")
elif number < 0:
    print("Negative Number")
else:
    print("Zero")


# 6. Largest of Two Numbers
a = int(input("\nEnter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Largest number:", a)
elif b > a:
    print("Largest number:", b)
else:
    print("Both numbers are equal")


# 7. Voting Eligibility
age = int(input("\nEnter your age: "))

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")


# 8. Simple Calculator
num1 = float(input("\nEnter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print("Result:", num1 + num2)
elif operator == "-":
    print("Result:", num1 - num2)
elif operator == "*":
    print("Result:", num1 * num2)
elif operator == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")


print("\nDay 2 Python Practice Completed!")

