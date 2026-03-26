# add student 
# show student info
student = []
student_info = {}
skill = set()
def get_student():
    student_name = input(" enter the student name:" )
    student_age =int(input(" enter the student age:" ))
    student_course = input(" enter the student course:") 
    student_skill_no = int(input(" enter the student skill no:"))
    for i in range(0, student_skill_no):
        student_skills = input("Enter unique skill:")
        skill.add(student_skills)

    student_info["name"] = student_name
    student_info["age"] = student_age
    student_info["course"] = student_course
    student_info["skills"] = skill
    student.append(student_info)

def printstudent():
    print(student)


while True:
    print("add student : 1")
    print("show student : 2")
    print("exit : 3")
    # print("add student")
    cmd = int(input("Enter cmd : "))
    if cmd == 1:
        get_student()
    elif cmd == 2:
        printstudent()
    else:
        break
