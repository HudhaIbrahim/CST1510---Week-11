class Student :
    def __init__ (self,MISIS,Name,prog,year,mark): # innit is a constructor
        self.__MISIS = MISIS # __ makes it private
        self.__Name = Name
        self.__prog = prog
        self.__year = year
        self.__mark = mark

    # def __init__ (self): # innit is a constructor
    #     self.__MISIS = "M010" # __ makes it private
    #     self.__Name = "name"
    #     self.__prog = "prog"
    #     self.__year = 1
    #     self.__mark = 0
    
    def __str__ (self):
        return f"Student: MISIS={self.__MISIS}, Name={self.__Name}, prog={self.__prog}, year={self.__year}, mark={self.__mark}"
    
    def result (self):
        if self.mark >= 40:
            return "Pass"
        else:
            return "Fail"

std1 = Student("M01088116", "John Doe", "CST1510", 2, 75)
std2 = Student("M01088117", "Jane Smith", "CST1510", 2, 39)


print(std1)
print(std2)
print(f"{std1.Name} result: {std1.result()}")
print(f"{std2.Name} result: {std2.result()}")

std3 = Student()
print(std3)

class Dog:
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed

# Create an instance of the Dog class
vuk = Dog("Vuk", 2, "Husky")
princess = Dog("Princess", 5, "Poodle")

def __str__ (self):
        return f"Dog: Name={self.name}, Age={self.age}, Breed={self.breed}"

print(vuk)
print(princess)

print(__str__(vuk))
print(__str__(princess))

class Car:
    def __init__(self, color, model, make_year, fuel_type):
        self.color = color
        self.model = model
        self.make_year = make_year
        self.fuel_type = fuel_type

def __str__ (self):
        return f"Car: Color={self.color}, Model={self.model}, Make Year={self.make_year}, Fuel Type={self.fuel_type}"

# Create an instance of the Car class
Audi = Car("Blue", "A4", 2020, "Diesel")
Volvo = Car("Green", "XC90", 2021, "Petrol")
Volvo2 = Car("Grey", "XC60", 2019, "Hybrid")

print(__str__(Audi))
print(__str__(Volvo))
print(__str__(Volvo2))
