from datetime import datetime


# ===============================
# 1. SEPARATED RESPONSIBILITIES
# ===============================

class GradeCalculator:
    """Handles GPA calculation separately."""
    GRADE_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "E": 0}

    @staticmethod
    def compute_gpa(grades):
        if not grades:
            return 0
        total = sum(GradeCalculator.GRADE_POINTS[g] for g in grades.values())
        return round(total / len(grades), 2)


class AttendanceCalculator:
    """Handles attendance percentage computation."""
    @staticmethod
    def compute_attendance(attendance_records):
        if not attendance_records:
            return 0
        
        percentages = []
        for course, records in attendance_records.items():
            if len(records) > 0:
                attendance_rate = (sum(records) / len(records)) * 100
                percentages.append(attendance_rate)

        return sum(percentages) / len(percentages) if percentages else 0


# ===============================
# 2. PERSON CLASS HIERARCHY
# ===============================

class Person:
    def __init__(self, person_id, name, email, phone=None):
        self.person_id = person_id
        self.name = name
        self.email = email
        self.phone = phone
        self.role = None

    def display_info(self):
        print(f"ID: {self.person_id}, Name: {self.name}, Email: {self.email}, Phone: {self.phone}")

    def update_contact(self, email, phone):
        self.email = email
        self.phone = phone
        print(f"{self.name}'s contact updated.")


class Student(Person):
    def __init__(self, student_id, name, email, phone=None):
        super().__init__(student_id, name, email, phone)
        self.role = "Student"
        self.courses = []
        self.grades = {}
        self.attendance = {}
        self.last_login = datetime.now()

    def register_course(self, course):
        if course.code not in [c.code for c in self.courses]:
            self.courses.append(course)
            print(f"{self.name} registered for {course.title}")
        else:
            print(f"{self.name} already registered for {course.title}")

    # ✓ REFACTORED method with low CC
    def calculate_performance(self):
        gpa = GradeCalculator.compute_gpa(self.grades)
        attendance_rate = AttendanceCalculator.compute_attendance(self.attendance)

        print(f"GPA: {gpa}, Attendance: {attendance_rate:.1f}%")

        if gpa >= 3.5 and attendance_rate >= 90:
            print("Excellent performance!")
        elif gpa < 2.0 or attendance_rate < 60:
            print("Warning: Poor performance")

        return gpa


class Course:
    def __init__(self, code, title, credit_hours, lecturer=None):
        self.code = code
        self.title = title
        self.credit_hours = credit_hours
        self.lecturer = lecturer
        self.students = []

    def enroll_student(self, student):
        self.students.append(student)
        student.register_course(self)
        print(f"{student.name} added to {self.title}")

    def display_details(self):
        print(f"{self.code}: {self.title}, Credits: {self.credit_hours}, "
              f"Lecturer: {self.lecturer.name if self.lecturer else 'TBA'}")
        print("Enrolled students:")
        for s in self.students:
            print(f"- {s.name}")


class Lecturer(Person):
    def __init__(self, staff_id, name, email, department):
        super().__init__(staff_id, name, email)
        self.role = "Lecturer"
        self.department = department
        self.courses = []

    def assign_course(self, course):
        if course not in self.courses:
            self.courses.append(course)
            course.lecturer = self
            print(f"{self.name} assigned to {course.title}")

    def submit_grades(self, students, course_code, grade):
        for s in students:
            s.grades[course_code] = grade
            print(f"Assigned grade {grade} to {s.name} for {course_code}")

    def print_summary(self):
        print(f"Lecturer: {self.name}")
        for c in self.courses:
            print(f"Teaching: {c.title} ({len(c.students)} students)")


# ===============================
# 3. REFACTORED REGISTRAR CLASS
# ===============================

class Registrar:
    def __init__(self):
        self.students = []
        self.courses = []
        self.lecturers = []

    def add_student(self, s):
        self.students.append(s)
        print(f"Added student {s.name}")

    def add_course(self, c):
        self.courses.append(c)

    def add_lecturer(self, l):
        self.lecturers.append(l)

    # ✓ REFACTORED INTO SUBMETHODS (lower CC)
    def full_report(self):
        print("\n=== Full University Report ===")
        self.print_courses()
        self.print_lecturers()
        self.print_students()

    def print_courses(self):
        for c in self.courses:
            c.display_details()

    def print_lecturers(self):
        for l in self.lecturers:
            l.print_summary()

    def print_students(self):
        for s in self.students:
            s.calculate_performance()


# ===============================
# 4. CLEANER MAIN FUNCTION
# ===============================

def main():
    reg = Registrar()

    # Setup Courses
    c1 = Course("CS101", "Intro to Programming", 3)
    c2 = Course("CS201", "Data Structures", 4)
    reg.add_course(c1)
    reg.add_course(c2)

    # Setup Lecturer
    l1 = Lecturer("L001", "Dr. Smith", "smith@uni.com", "CS")
    reg.add_lecturer(l1)
    l1.assign_course(c1)

    # Setup Students
    s1 = Student("S001", "Alice", "alice@uni.com")
    s2 = Student("S002", "Bob", "bob@uni.com")
    reg.add_student(s1)
    reg.add_student(s2)

    # Enrollment
    c1.enroll_student(s1)
    c1.enroll_student(s2)

    # Grades
    l1.submit_grades([s1, s2], "CS101", "A")

    # Attendance
    s1.attendance["CS101"] = [True, True, False, True]
    s2.attendance["CS101"] = [True, False, True, False]

    # Report
    reg.full_report()


if __name__ == "__main__":
    main()
