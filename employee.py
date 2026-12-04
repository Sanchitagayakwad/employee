employees = []
def add_employee():
    name = input('Enter the employee is name')
    age = input('Enter employee is age ')
    job = input('Enter the employee is job')
    salary = float(input('Enter the employee is salary')) 
    employees.append({
        'name': name,
        'age': age,
        'job': job,
        'salary': salary
    })
    print('the employee has been succssfully added')

def list_employees():
    if not employees:
        print('there are no employees')
    else:
        print('last employees')
        for i, employee in enumerate(employees, start=1):
            print(f"{i}. name : {employee['name']} | job : {employee['job']} | age : {employee['age']} | salary : {employee['salary']}")
        print()

def search_employee():
    name = input("enter employee name for search")
    found = False
    for employee in employees:
        if employee['name'].lower() == name.lower():
            print(f"the employee was found : {employee}")
            found = True
            break
    if not found :
            print('employee does not exist ')

def delete_employee():
            name = input('Enter the name employee of you want to dalete ')
            for employee in employees:
                 if employee['name'].lower() == name.lower():               
                     employees.remove(employee)
                     print('the employee has been dalete')
                     return
            print('the employee does not exist')
def menu():
     while True:
          print('employee mangement program')
          print('1. add employee')
          print('2. show employee')
          print('3. delete employee')
          print('4.exit')

          choice = input('choice from the list')

          if choice == '1':
               add_employee()
          elif choice == '2':
               list_employees()
          elif choice == '3':
               search_employee()
          elif choice == '4':
               delete_employee()        
          elif choice == '5':
               print('exised from program')
               break
          else:
               print('invalid choice , try agian please')