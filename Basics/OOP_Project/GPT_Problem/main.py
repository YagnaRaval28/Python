class Student:

    def __init__(self, name, student_id, marks):
        self.student_id=student_id
        self.name = name
        self.marks = marks
        self.menu()
    def display(self):
        print(f"Student ID: {self.student_id}\nName: {self.name}\nMarks: {self.marks}")
    def store(self):
        user_permission=input("Do you want to store the student data to a file? (yes/no): ").lower()
        if user_permission=="yes":
            with open("student.txt","a") as f:
                f.write(f"Student ID: {self.student_id}, Name: {self.name}, Marks: {self.marks}\n")
            print("Data stored successfully in student.txt")
        else:
            print("Data not stored.")
    def view_all(self):
        try:
            with open("student.txt","r") as f:
                data=f.read()
                print("Stored Student Data:\n",data)
        except FileNotFoundError:
            print("No data found. The file does not exist.")
    def menu(self):
        while True:
            choice=input("""
            Choose an option:
                1. Display Student Details
                2. Store Student Details
                3. View All Stored Students
                4. Exit
                            """)
            if choice=="1":
                self.display()
            elif choice=="2":
                self.store()
            elif choice=="3":
                self.view_all()
            elif choice=="4":
                print("Exiting the program.")
                break
            else:
                print("Invalid choice. Please try again.")
s1=Student("Yagna", "S101", 95)     
s2=Student("Alex", "S102", 88)
s3=Student("Maria", "S103", 92)
s4=Student("John", "S104", 85)                     