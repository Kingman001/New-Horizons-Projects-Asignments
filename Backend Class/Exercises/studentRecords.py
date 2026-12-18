
Students = [
    {"fullName": "Josh Life", "mathScore": 98, "englishScore": 78, "programmingScore": 100, "average": ""},
    {"fullName": "Abby Waters", "mathScore": 78, "englishScore": 100, "programmingScore": 69, "average": ""},
    {"fullName": "Lizzy Star", "mathScore": 88, "englishScore": 98, "programmingScore": 70, "average": ""},
    {"fullName": "Adams Way", "mathScore": 62, "englishScore": 78, "programmingScore": 100, "average": ""},
    {"fullName": "Sun Josh", "mathScore": 99, "englishScore": 95, "programmingScore": 100, "average": ""}
]


# 1. Search for a student
def searchStudent(queryName):
    for student in Students:
        if student["fullName"].lower() == queryName.lower():
            return student

    return None


# 2. Collect and validate scores
def getScores():
    subjects = ["mathScore", "englishScore", "programmingScore"]

    scores = {}

    for subject in subjects:
        while True:
            try:
                score = int(input(f"Enter {subject} score: "))

                if 0 <= score <= 100:
                    scores[subject] = score
                    break
                else:
                    print("Score must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    return scores


# 3. Calculate average
def calculateAverage(scores):
    total = (
        scores["mathScore"] +
        scores["englishScore"] +
        scores["programmingScore"]
    )

    return total / 3


# 4. Display student record
def displayStudent(student):
    print("\nStudent Record")
    print("-------------------------")
    print(f"Name: {student['fullName']}")
    print(f"Maths: {student['mathScore']}")
    print(f"English: {student['englishScore']}")
    print(f"Programming: {student['programmingScore']}")
    print(f"Average: {calculateAverage(student):.2f}")
    print("-------------------------")


# 5. Update student record
def updateStudent(student):
    print(f"\nUpdating record for {student['fullName']}")

    scores = getScores()

    student.update(scores)
    student["average"] = calculateAverage(student)

    print("\nStudent record updated successfully!")
    displayStudent(student)


# 6. Add a new student
def addStudent(queryName):
    print(f"\nAdding {queryName} to the student records.")

    scores = getScores()

    newStudent = {
        "fullName": queryName,
        **scores,
        "average": ""
    }

    newStudent["average"] = calculateAverage(newStudent)

    Students.append(newStudent)

    print("\nNew student record added successfully!")
    displayStudent(newStudent)


# 7. Main program
def main():
    queryName = input("Enter the name of the student to search: ").strip()

    if not queryName:
        print("Student name cannot be empty.")
        return

    student = searchStudent(queryName)

    if student:
        print(f"\nStudent found: {student['fullName']}")

        updateChoice = input(
            "Do you want to update this student's scores? (yes/no): "
        ).strip().lower()

        if updateChoice == "yes":
            updateStudent(student)
        else:
            displayStudent(student)

    else:
        print(f"\n{queryName} not found!")

        addChoice = input(
            f"Do you want to add {queryName}? (yes/no): "
        ).strip().lower()

        if addChoice == "yes":
            addStudent(queryName)

        else:
            print("No new student was added.")


# Run the program
main()
