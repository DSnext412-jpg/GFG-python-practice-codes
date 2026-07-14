class Employee:
    def __init__(self, name, salary):
        self.name = name          # public attribute
        self.__salary = salary    # private attribute

emp = Employee("Fedrick", 50000)
print(emp.name)       
print(emp.__salary)

'''
Why do we need Encapsulation?
Protects data from unauthorized access and accidental modification.
Controls data updates using getter/setter methods with validation.
Enhances modularity by hiding internal implementation details.
Simplifies maintenance through centralized data handling logic.
Reflects real-world scenarios like restricting direct access to a bank account balance.
'''
