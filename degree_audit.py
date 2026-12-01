# degree_audit.py
# Degree Progress Tracker
# This program checks the student's name, then shows a menu.

from student_record import student_record


def print_course(course):
    print(course["code"] + " - " + course["title"] + " - " +
          str(course["credits"]) + " credits - " + course["status"])


def show_courses_by_status(status):
    print()
    found = False
    for course in student_record["courses"]:
        if course["status"] == status:
            print_course(course)
            found = True
    if found == False:
        print("No courses found.")

 # show every course
def show_all_courses():
    print()
    for course in student_record["courses"]:
        print_course(course)

 # add up the credits for each status
def show_progress():
    completed = 0
    in_progress = 0
    not_started = 0

    for course in student_record["courses"]:
        if course["status"] == "completed":
            completed = completed + course["credits"]
        elif course["status"] == "in_progress":
            in_progress = in_progress + course["credits"]
        elif course["status"] == "not_started":
            not_started = not_started + course["credits"]

    total = completed + in_progress + not_started

# only completed credits count toward the percentage
    percent = completed / total * 100

    print()
    print("Total required credits:", total)
    print("Completed credits:", completed)
    print("In progress credits:", in_progress)
    print("Not started credits:", not_started)
    print(f"Completion percentage: {percent:.2f}%")

# ask for a course code and look for it
def search_course():
    code = input("Enter the full course code: ")
    code = code.strip().lower()

    for course in student_record["courses"]:
        if course["code"].lower() == code:
            print()
            print_course(course)
            return

    print("Course not found in your degree plan.")


def check_student():
    while True:
        name = input("Enter student name (or q to quit): ")
        name = name.strip().lower()

        if name == "q":
            return False
        elif name == student_record["name"].lower():
            print("Welcome,", student_record["name"])
            return True
        else:
            print("Student not found. Please try again.")


def main():
    if check_student() == False:
        print("Goodbye!")
        return

    while True:
        print()
        print("1. View degree progress")
        print("2. View completed courses")
        print("3. View courses in progress")
        print("4. View courses not yet started")
        print("5. View all courses")
        print("6. Search for a course")
        print("7. Exit")

        choice = input("Choose an option: ")
        choice = choice.strip()

        if choice == "1":
            show_progress()
        elif choice == "2":
            show_courses_by_status("completed")
        elif choice == "3":
            show_courses_by_status("in_progress")
        elif choice == "4":
            show_courses_by_status("not_started")
        elif choice == "5":
            show_all_courses()
        elif choice == "6":
            search_course()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


main()
