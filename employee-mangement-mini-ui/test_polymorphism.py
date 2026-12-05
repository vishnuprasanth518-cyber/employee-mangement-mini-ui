from employee import employee
from developer import developer
from manager import manager

employees=[
    employee(101,"jhon","jhon@example.com"),
    developer(201,"alice","alice@example.com","python"),
    manager(301,"bob","bob@example.com","python",5) 
]
for employee in employees: 
    print(employee.display_details())