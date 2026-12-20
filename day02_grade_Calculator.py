print("Student Grade Calculator")
name = input("enter student name: ")
mark = int(input("enter student mark: "))
if mark >= 90:
    grade = "A"
elif mark >= 80:
    grade = "B"
elif mark >=70:
    grade = "C"
else:
    print("fail")
print("Name: ",name)
print("Mark: ",mark)
print("Grade: ",grade)