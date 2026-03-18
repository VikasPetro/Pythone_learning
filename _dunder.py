class Employee:
    company = "hp";
    def __init__(self,name,salary):
        self.name = name;
        self.salary = salary;
    
    # this is for user the str method
    def __str__(self):
         return f"the name is  {self.name} and salary is {self.salary}"
    #this is for developers for debugging
    def __repr__(self):
        return f"name:{self.name}\nsalary : {self.salary}"

e = Employee("vikas",50000);
print(e.name,e.salary);
print(str(e));
print(repr(e));