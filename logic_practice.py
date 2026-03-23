age = int(input("Enter your age"))
if age >= 21:
    print("You are eligible to buy alcoholic drinks")
else:
    print("You are not eligible to buy alcoholic drinks")
num1 = float(input("Enter the first number:"))
num2 = float(input("Enter the second number:"))
print(f"{num1}=={num2}:{num1 == num2}")
print(f"{num1} != {num2}: {num1 != num2}")
print(f"{num1} < {num2}: {num1 < num2}")
print(f"{num1} > {num2}: {num1 > num2}")
print(f"{num1} <= {num2}: {num1 <= num2}")
print(f"{num1} >= {num2}: {num1 >= num2}")
num1 = int(input("Enter test score"))
if num1 >= 70:
   print("You have passed the test")
else:
   print("You have not passed the test")
num2 = int(input("Enter attendance percentage"))
if num2 >= 80:
   print("You have passed the class")
else:
   print("You have not passed the class")
has_student_id = input("Are you a student with an ID card? (yes/no): ").lower()
has_library_card = input("Do you have a library card? (yes/no): ").lower()
if has_student_id == "yes" or has_library_card == "yes":
   print("You may enter and use the library")
else:
   print("Access denied. You must have a student ID or library card.")
is_banned = input("Are you banned from our system? (yes/no): ").lower()
if not is_banned == "yes":
   print("You may access the system.")
else:
   print("Acess denied. You are banned from the system.")


gpa = float(input("Enter your GPA:"))
volunteer_hours = int(input("Enter your volunteer hours: "))
leadership = input("Do you hold a leadership position? (yes/no): ").lower()
if gpa >= 3.5 and (volunteer_hours >= 50 or leadership == "yes"):
   print("You qualify for the scholarship")
else:
   print("You do not qualify for the scholarship.")
