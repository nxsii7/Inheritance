# 1.SINGLE INHERITANCE
class Person:
    def __init__(self, name, age):
        self.name = name  
        self.age = age    

    def live(self):
        print(f"{self.name} is {self.age} years old.")

class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course  

    def study(self):
        print(f"She is studying {self.course} at DMMMSU-NLUC")

print("SINGLE INHERITANCE")
student = Student("Angeli Realin", 20, "Information Systems")
student.live()
student.study()
print()

# 2.MULTIPLE INHERITANCE
class Skills:
    def __init__(self, skill):
        self.skill = skill  

class Experience:
    def __init__(self, years):
        self.years = years 

class Employee(Skills, Experience):
    def __init__(self, skill, years, name):
        Skills.__init__(self, skill)
        Experience.__init__(self, years)
        self.name = name 

    def show_info(self):
        print(f"Employee Name: {self.name}")
        print(f"Skill: {self.skill}")
        print(f"Years of Experience: {self.years}")

print("MULTIPLE INHERITANCE")
employee = Employee("Programming", 5, "Andrea Garcia" )
employee.show_info()
print()

# 3.MULTILEVEL INHERITANCE
class Person:
    def __init__(self, name):
        self.name = name  

    def identity(self):
        print(f"Engr.{self.name} is a motivated and hardworking person.")

class Worker(Person):
    def __init__(self, name, job):
        super().__init__(name)
        self.job = job 

    def work(self):
        print(f"He works as a {self.job}.")

class Supervisor(Worker):
    def __init__(self, name, job, team_size):
        super().__init__(name, job)
        self.team_size = team_size  

    def supervise(self):
        print(f"Engr.{self.name} supervises a team of {self.team_size} workers.")

print("MULTILEVEL INHERITANCE")
supervisor = Supervisor("Reyes", "Engineer", 4)
supervisor.identity()
supervisor.work()
supervisor.supervise()
print()

# 4.HIERARCHICAL INHERITANCE
class PersonBase:
    def __init__(self, name):
        self.name = name  

    def start_day(self):
        print(f"{self.name} starts the day prepared for work.")

class Teacher(PersonBase):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject 

    def teach(self):
        print(f"He teaches {self.subject} to students.")

class Doctor(PersonBase):
    def __init__(self, name, department):
        super().__init__(name)
        self.department = department  

    def care(self):
        print(f"She cares for patients in the {self.department} department.")

print("HIERARCHICAL INHERITANCE")
teacher = Teacher("Mr.Villanueva", "Programming")
doctor = Doctor("Dr.Bautista", "Pediatrics")
teacher.start_day()
teacher.teach()
doctor.start_day()
doctor.care()
print()

# 5.HYBRID INHERITANCE
class Individual:
    def __init__(self, name, age):
        self.name = name  
        self.age = age    

    def introduce(self):
        print(f"My name is {self.name}, and I am {self.age} years old.")

class Professional(Individual):
    def __init__(self, name, age, profession):
        super().__init__(name, age)
        self.profession = profession  

    def work(self):
        print(f"I work as a {self.profession}.")

class Creator:
    def __init__(self, project_type):
        self.project_type = project_type  

    def create_project(self):
        print(f"I create {self.project_type} projects.")

class ProfessionalCreator(Professional, Creator):
    def __init__(self, name, age, profession, project_type):
        Professional.__init__(self, name, age, profession)
        Creator.__init__(self, project_type)

    def showcase(self):
        print(f"{self.name} delivers {self.project_type} projects professionally.")

print("HYBRID INHERITANCE")
pc = ProfessionalCreator("Amelia Flores", 27, "Web Developer", "digital web")
pc.introduce()
pc.work()
pc.create_project()
pc.showcase()
