print("---Final POO---")

filename = "student.txt"

try :
    file = open(filename,"r")
    lines = file.readlines()
    file.close()
except FileNotFoundError :
    print("File is empty")
    exit()

class Student :
    def __init__(self,name,age,grade):
        self.name = name 
        self.age = age 
        self.set_grade(grade)
    
    def get_grade(self):
        return self.__grade
    def set_grade(self,new_grade):
        if 0 <= new_grade <= 20:
            self.__grade = new_grade
        else :
            self.__grade = 0

    def is_passed(self):
        return self.get_grade() >= 10 
    
class Excellent_student(Student) :
    def is_passed(self):
        return self.get_grade() >= 14
    


students_list =[]
failed = []
Excellentstudent = []

for line in lines :
    name,age,grade = line.strip().split(",")
    age = int(age)
    grade = int(grade)

    if grade >= 15:
        student = Excellent_student(name,age,grade)
        Excellentstudent.append(student)

    elif grade < 10 :
        student = Student(name,age,grade)
        failed.append(student)


    students_list.append(student)

passed = []

for student in students_list:
    if student not in failed:
        passed.append(student)


print(f"/{len(Excellentstudent)}/ are the excellent student")
print(f"/{len(failed)}/ is the number of students that failed ")
print(f"/{len(students_list)}/ is the number of students ")
print(f"//{len(passed)}// that passed")


largest = None
for student in students_list:
    if largest is None or largest.get_grade() < student.get_grade():
        largest = student

print("largest is ",largest.get_grade(),largest.name )


smallest = None 
for student in students_list:
    if smallest is None or smallest.get_grade() > student.get_grade():
        smallest = student 

print(f"{smallest.get_grade()} is the smallest grade from {smallest.name}")


total = 0 
for student in students_list:
    total += student.get_grade()

average = total / int(len(students_list))

print(f"{int(total)} is the total of the grades")
print(f"{int(average)} is the average of the grades ")