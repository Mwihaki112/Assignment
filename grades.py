def student_grade_manager():

    #Dictionary to store student names and their corresponding grades
    students = {
        "Janet": 85,
        "John": 90,
        "Emily": 78,
        "Michael": 92,
        "Sarah": 88,
        "David": 80,
        "Anna": 95
    }

    #Calculate the average grade
    total_grades = sum(students.values())
    count_students = len(students)
    average_grade = total_grades / count_students

    #Find the highest
    top_student = max(students, key=students.get)
    top_score = students[top_student]   

    #Convert top student name to uppercase
    top_student_upper = top_student.upper()
    #Print the results
    print(f"Average Grade: {average_grade:.2f}")
    print(f"Top Student: {top_student_upper}")
    print(f"Top Score: {top_score}")    

    #Run the function
student_grade_manager()