# Student class definition
class Student:
    # Class-level variable
    college = "BCA Department"

    # Method to register a student
    def register(self):
        # Local variable inside the method
        default_name = "Guest Student"
        # Reading user input and assigning to instance variable
        self.name = input("Enter Student Name: ") or default_name
        self.age = input("Enter Student Age: ")
        print(f"Student: {self.name}, Age: {self.age}, College: {self.college}")

# Course class definition
class Course:
    # Class-level variable
    stream = "Computer Science"

    # Method to select course
    def select_course(self):
        # Local variable inside the method
        default_course = "Python Programming"
        # Reading user input and assigning to instance variable
        self.course_name = input("Enter Course Name: ") or default_course
        self.duration = "3 Years"
        print(f"Course: {self.course_name}, Stream: {self.stream}, Duration: {self.duration}")

# Faculty class definition
class Faculty:
    # Class-level variable
    designation = "Assistant Professor"

    # Method to assign faculty
    def assign_faculty(self):
        # Local variable inside the method
        default_faculty = "Mrs. Harini"
        # Reading user input and assigning to instance variable
        self.faculty_name = input("Enter Faculty Name: ") or default_faculty
        print(f"Faculty: {self.faculty_name}, Title: {self.designation}")

# Object creation and method calls
if __name__ == "__main__":
    print("--- BCA Department Operations ---")
    # Instantiate Student object
    s = Student()
    s.register()

    # Instantiate Course object
    c = Course()
    c.select_course()

    # Instantiate Faculty object
    f = Faculty()
    f.assign_faculty()
