# Student management system
class Student:
      all_student=[]
      def __init__(self,name,student_id, age, course, marks):
        self.name= name
        self.student_id= student_id
        self.age = age 
        self.course = course 
        self.marks= marks
      

      def update_marks(self,new_marks):
         self.marks= new_marks
         print("New marks added successfully")
      @classmethod
      def find_student_by_stuent_id(cls,student_id):
         for student in cls.all_student:
            if student.student_id_number == student_id:
               return student
         return None

      def show_details(self):
         print(f"name:", self.name)
         print(f"student_id:",self.student_id)
         print(f"age:",self.age)
         print(f"course:",self.course)
         print(f"marks:",self.marks)

# Add student
@classmethod
def add_student(cls):
   name= input("Enter the name of student")
   student_id=input("Enter the student ID number")
   age=int(input("Enter the age of the student"))
   course=input("Enter the course of the studnt")
   marks=int(input("Enter the marks of the student"))
   student = cls(name,student_id,age,course,marks)
   cls.all_student.append(student_id)
   print("Student name added successfully")

#update marks
@classmethod
def update_marks(cls):
   student_id=input("Enter the student_id to update marks")
   student=cls.find_student_by_student_id(student_id)
   if student:
      new_marks=int(input("Enter the new marks of student:"))
      student.update_marks(new_marks)
      print("Student marks updated successfully")
   else:
      print("Student is not found")

#View all student
@classmethod
def  view_all_student(cls):
   if not cls.all_student:
      print("Student not found")
      return
   for student in cls.all_student:
       student.show_details()

def delete_student():
    student_id=input("Enter the student id number:")

    for student in student:
        if student["student_id"]==student_id:
            student.remove(student)
            print("Student information deleted successfully")
            return
        else:
            print("Student not found")


def  menu ():
   while True:
         print("=========Student Management System========")
         print("1. Add student",)
         print("2. Update marks",)
         print("3. View all student")
         print("4. Delete student",)
         print("5.Exit",)

         number=int(input("Enter your option 1-5 :"))

         if  number=='1':
             Student.addstudent()
         elif number=='2':
             Student.update_marks()
         elif number=='3':
             Student.view_all_student()
         elif number=='4':
             Student.delete_student()
         elif number=='5':
             print("Exit from the system. Thank You!")
             break
         else:
             print("Something gone wrong. Please try again")

if __name__=="__main__":
   menu()
   
   





