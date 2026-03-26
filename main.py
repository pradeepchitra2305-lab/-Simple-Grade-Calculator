print("Welcome to the Grade Calculator!") 
name = input("Enter your name: ") 
math = float(input("Enter marks in Math (0-100): ")) 
science = float(input("Enter marks in Science (0-100): ")) 
english = float(input("Enter marks in English (0-100): ")) 
total = math + science + english 
average = total / 3 
print("\n----- Grade Report -----") 
print("Student Name:", name) 
print("Math:", math) 
print("Science:", science) 
print("English:", english) 
print("Total Marks:", total) 
print("Average Marks:", round(average, 2)) 
if average >= 90: 
grade = "A+" 
elif average >= 75: 
grade = "A" 
elif average >= 60: 
grade = "B" 
elif average >= 50: 
grade = "C" 
else: 
grade = "Fail" 
print("Grade:", grade) 
print("------------------------") 
