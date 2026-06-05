#Dictionary to store employee details

employees = {}

#Function to add employee

def  add_employee(emp_id,name,age,salary,department):

    employees[emp_id]={
        "Name":name,
        "Age":age,
        "Salary":salary,
        "Department":department
    }

    print(f"\nEmployee {name} added successfully!\n")

#Function to view  all  Employees  :

def view_employee():

    if employees:
        for   emp_id,emp_details  in employees.items():
            print(f"ID : {emp_id}, Details :  {emp_details}")
    else:
        print("\n NO Employees Added Yet!")
#Function to update Employee Details

def update_employee(emp_id,name=None,age=None,salary=None,department=None):
    try:
        if emp_id in employees:
            if name:
                employees[emp_id]["Name"]  = name

            if age:
                employees[emp_id]["Age"] = age

            if salary:
                employees[emp_id]["Salary"] = salary

            if department:
                employees[emp_id]["Department"] = department

            print(f"Employee {emp_id} Updated Successfully...!")

        else:
            print(f"Employee with ID{emp_id} Not Found")

    except KeyError  as e:
        print(f"Error Updating  Employee  Details:{e}")


#Function  to remove an employee:

def remove_employee(emp_id):

    try:
        emp = employees.pop(emp_id)

        print(f"Employee {emp['Name']} Removed Successfuly...!")

    except KeyError :

        print(f"Employee with ID {emp_id} Not Found")

#Function to save employee data to a file without JSON

def save_to_file(filename):
   
    try:

        with open(filename,"w") as file:

            for  emp_id,details in employees.items():

                line   = f"{emp_id} :-> {details['Name']},{details["Age"]},{details['Salary']},{details['Department']}\n"
                file.write(line)

        print(f"Employee data Saved Successfuly...!")

    except Exception  as e:
        print(f"Error : {e}")

#Function To Load employee data from a file without JSON

def load_from_file(filename):

    try:

        with open(filename,'r') as file:

            global  employees

            employees = {} # clear the existing before loading  

            for line in  file:
                emp_data = line.strip().split(',')
                emp_id,name,age,salary,department =emp_data

                employees[emp_id] = {
                    "Name":name,
                    "Age":age,
                    "Salary":salary,
                    "Department":department
                }
        print(f"Employee data  Loaded  Successfuly...!")

    except  FileNotFoundError:

        print(f"File  {filename} not found")

    except Exception as e:
        print(f"Error : {e}")

# Main Menu  Function

def  menu():

     while  True:

        print("\n Welcome To The  Employee Management System : ")

        print("1. Add  Employee")
        print("2. View  Employee")
        print("3. Update  Employee")
        print("4. Delete Employee")
        print("5. Save To  File")
        print("6. Load From File")
        print("7. Exit")


        choice = input("Enter Your Choice : ")

        if choice == "1":

            emp_id = input("Enter Employee ID : ")
            name = input("Enter Employee Name : ")
            age = input("Enter Employee Age : ")
            salary = input("Enter Employee Salary : ")
            department = input("Enter Employee Department : ")

            add_employee(emp_id,name,age,salary,department)

        elif  choice == "2":
            view_employee()

        elif  choice == "3":
            
            emp_id = input("Enter Employee ID to update : ")
            name = input("Enter New Name(Leave Blank to  skip)")or None
            age = input("Enter New age(Leave Blank to  skip)")or None
            salary = input("Enter New salary(Leave Blank to  skip)")or None
            department = input("Enter New department(Leave Blank to  skip)")or None

            update_employee(emp_id,name,age,salary,department)

        elif  choice == "4":

            emp_id = input("Enter Employee ID to Remove : ")
            
            remove_employee(emp_id)

        elif  choice == "5":

            filename = input("Enter filename to Save to : ")

            
            save_to_file(filename)

        elif  choice == "6":

            filename = input("Enter filename to load from : ")

            load_from_file(filename)

        elif  choice == "7":
            break

menu()        




    


