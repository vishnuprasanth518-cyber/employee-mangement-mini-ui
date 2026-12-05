from employee import employee
from developer import developer
from manager import manager

#employee
employee1=employee(101,"jhon","john@example.com")
employee2=employee(102,"peter","peter@example.com")
employee3=employee(103,"hari","hari@example.com")

print(employee1.display_details())
print(employee2.display_details())
print(employee3.display_details())

#developer

developer=developer(201,"peter","peter@example.com","python")
print(developer.display_details())

#manager

manager=manager(301,"hari","hari@example.com","python",5)
print(manager.display_details())