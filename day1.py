#Problem 1 — Greeting
#name = input("Heyy hii whats your name? ")
#print("HELLO", name,"!")

#Problem 2 — Full Name
first_name = input("What is your first name? ")
last_name = input("What is your last name? ")
print("Hello", first_name, last_name, "!")

#Problem 3 — Loud Voice
first_name = input("What is your first name? ")
last_name = input("What is your last name? ")
print("HELLO", first_name.upper(), last_name.upper(), "!")

#Problem 4 — Remove Spaces
first_name = input("What is your first name? ")
last_name = input("What is your last name? ")
print("Hello", first_name.strip(), last_name.strip(), "!")

#Problem 5 — Proper Name
first_name = input("What is your first name? ")
last_name = input("What is your last name? ")
[print("Hello", first_name.capitalize(), last_name.capitalize(), "!")]    

#Problem 6 — Calculator
first_no = input("Enter first Number? ")
last_no = input("Enter second Number? ")

print("The Addition of", first_no, "and", last_no, "is", int(first_no) + int(last_no))
print("The Subtraction of", first_no, "and", last_no, "is", int(first_no) - int(last_no))
print("The Multiplication of", first_no, "and", last_no, "is", int(first_no) * int(last_no))   
print("The Division of", first_no, "and", last_no, "is", int(first_no) / int(last_no))

#Problem 7 — Bill Splitter
input_bill = float(input("Enter the total bill amount: "))
num_people = int(input("Enter the number of people to split the bill: "))
x = round(input_bill / num_people, 2)
print(f"Each person should pay: ${x:.2f}")