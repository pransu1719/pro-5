class Person:
    def _init_(self, name, age):
       self.name= name
       self.age= age

    def show(self):
         print(f"name: {self.name}")
         print(f"age: {self.age}")

class Employee(Person):
   def _init_(self, name, age, emp_id, salary):
         super()._init_(name,age)
         self.emp_id =emp_id
         self.salary =salary

   def show(self):
        super().show()
        print(f"Employee ID:(self.emp_id)")
        print(f"salary:(self.salary)")

class Manager(Employee):
   def _init_(self, name, age, emp_id, salary):
         super()._init_(name,age,emp_id,salary)
         self.department= department   

   def show(self):
       super().show()
       print(f"Department: {self.department}")


while True:
      print("Python OOP Project: Employee Management System---")
      print("Choose an operation")
      print("Create a Person")
      print("Create an Employee")
      print("Create a Manager")
      print("Show details")
      print("Exit")

      choice=int(input("Enter your choice"))

      if choice == 1:
         name= input("Enter name:")
         age= int(input("Enter age"))
         print(f"Person create with name: {name}")
         print(f"Person create with age: {age}")

      elif choice == 2:
           name= input("Enter name:")
           age= int(input("Enter age"))
           emp_id= int(input("Enter emp_id"))
           salary= int(input("Enter salary"))
           print(f"employee create with name: {name}")
           print(f"employee create with age: {age}")
           print(f"employee create with employee ID: {emp_id}")
           print(f"employee create with salary in : ${salary}")

      elif choice == 3:
           name= input("Enter name:")
           age= int(input("Enter age"))
           emp_id= int(input("Enter emp_id"))
           salary= int(input("Enter salary"))
           print(f"manager create with name: {name}")
           print(f"manager create with age: {age}")
           print(f"manager create with ID: {emp_id}")
           print(f"manager create with salary in : ${salary}")

      elif choice == 4:
           print("choose details to show:")
           print("1. Person")
           print("2. Employee")
           print("3. Manager")
           sub_choice = int(input("Enter choice: "))
           if sub_choice == 1:
               print("displaying person details")
               print(f"Person create with name: {name}")
               print(f"Person create with age: {age}")
           elif sub_choice == 2:
               print("displaying employee details")
               print(f"employee create with name: {name}")
               print(f"employee create with age: {age}")
               print(f"employee create with employee ID: {emp_id}")
               print(f"employee create with salary in : ${salary}")
           elif sub_choice == 3:
               print("displaying manager details")
               print(f"manager create with name: {name}")
               print(f"manager create with age: {age}")
               print(f"manager create with ID: {emp_id}")
               print(f"manager create with salary in : ${salary}")
               
           else:
               print("invalidsub choice.")
      elif choice == 5:
           print("Exiting the system. All resources have been freed.")
           print("Goodbye!")
           break
      else:
           print("Invalid choice. Please select a valid option.")
            
          
     
    
     
