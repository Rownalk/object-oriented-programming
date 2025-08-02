class Employee:
    company = "PPBCorp"
    def __init__(self, name,salary):
        self.name = name
        self.salary = salary
    def display_info(self):
        print(f"Name: {self.name}, Salary: ${self.salary}, Company: {Employee.company}")

    @classmethod
    def change_company(cls,new_company):
        cls.company = new_company

emp1 = Employee("Shreya", 76000)
emp2 = Employee("Rina", 95000)

emp1.display_info()

Employee.change_company("DataTech")

emp1.display_info()
emp2.display_info()
        
