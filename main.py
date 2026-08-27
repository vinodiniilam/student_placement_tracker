class StudentProfile:
    platform="Kodnest"
    total_students=0

    def __init__(self,student_id,name,branch,score):
        self.name=name
        self.student_id=student_id
        self.branch=branch
        self.__score=score
    @property
    def score(self):
        return self.__score
    @score.setter
    def score(self,value):
        if value>=0 and value<=100:
            self.__score=value
        else:
            print("Invalid score. score must be between 0 and 100")
    @staticmethod
    def is_valid_score(score):
        if score>=0 and score<=100:
            return True
        return False
    @staticmethod
    def normalize_name(name):
            return name.strip().title()
    def get_placement_status(self):
        if self.__score>=0 and self.__score<=59:
            return "Not Ready"
        elif self.__score>=60 and self.__score<=79:
            return "Needs More Practice"
        elif self.score>=80 and self.score<=100:
            return "Placement Ready"
    def display_profile(self):
        return (f"Student ID: {self.student_id}\n"
                f"Name: {self.name}\n"
                f"Branch: {self.branch}\n"
                f"Mock Score: {self.__score}\n"
                f"placement_Status: {self.get_placement_status()}\n"
                f"Platform: {self.platform}")
    @classmethod
    def from_string(cls,student_data):
        student_id,name,branch,score=student_data.split(",")
        return cls(student_id,name,branch,int(score))

    @classmethod
    def change_platform(cls,new_platform):
        StudentProfile.platform=new_platform
    @classmethod
    def show_total_students(cls):
        print("Total Students: ",StudentProfile.total_students)
students=[]
print("===== Student Placement Tracker =====")
print("1. Add Student")
print("2. Display All Students")
print("3. Update Student Score")
print("4. Change Platform")
print("5. Show Total Students")
print("6. Exit")
while True:
    choice=int(input("Enter your choice:"))
    if choice==1:
        student_data=input("enter the student data: ")
        student=StudentProfile.from_string(student_data)
        for s in students:
            if s.student_id ==student.student_id:
                print("Student ID  already exists")
                break
        else:
            students.append(student)
            StudentProfile.total_students+=1
            print("Student added successfully")
    elif choice==2:
        if len(students)==0:
            print("No Students Found")
        else:
            for student in students:
                print(student.display_profile())
    elif choice==3:
        S_id=input("Enter Student ID: ")
        new_score=int(input("Enter new score: "))
        for student in students:
            if student.student_id==S_id:
                student.score=new_score
                print("Score updated successfully")
                print("Updated Score: ",student.score)
                print("Updated_placement_status:",student.get_placement_status())
                break
        else:
            print("Student ID not found")
    elif choice==4:
        new_platform=input("enter the platform name: ")
        StudentProfile.change_platform(new_platform)
        print("Platform changed successfully")
    elif choice==5:
        StudentProfile.show_total_students()
    elif choice==6:
        print("Thank You For Using Student Placement Tracker")
        break
    else:
        print("Invalid Choice")

                
        

        




        

