student_data= {}
print("Welcome to student data software")

gpa_data= []
student= input("What is the student name \n")
for i in range (4):
    gpaText = input("What is the gpa for the course, + str(i)")
    gpa= float(gpaText)
    gpa_data.append(gpa)

sum = 0
for gpa in gpa_data:
    sum += gpa

avg_gpa= sum/4

student_data[student]= avg_gpa

print(student_data)