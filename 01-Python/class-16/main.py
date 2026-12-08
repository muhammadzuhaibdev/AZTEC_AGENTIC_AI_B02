class Car:
    def __init__(self, a, b, c):
        self.make = a
        self.model = b
        self.color = c

    def start(self):
        print("Carr Engine Started!")

    def stop(self):
        print("Carr Engine Stopped!")


class ElectricCar(Car):
    def __init__(self, a, b, c, d):
        super().__init__(a, b, c)
        self.batteryTiming = d

class GasCar(ElectricCar):
    def __init__(self):
        self.gassQty = '10K'

output = ElectricCar("Sonata", "TRY56789", "White", "24H")
output.start()
output.stop()
print(output.__dict__)


# car1 = Car("Sonata", "TRH-768", "Black")
# car2 = Car("Corolla", "SHG-67890", "white")
# print(car1.__dict__)
# print(car2.__dict__)


# Encapsulation

# abstration

# Polymorphisam


# # OOP
# class StudentClass:
#     def __init__(self, name, email, age):
#         self.name = name
#         self.email = email
#         self.age = age

#     def register(self):
#         print("Student Registered Successfully!")

#     def enroll(self):
#         print("Student Enrolled Successfully!")

# output = StudentClass("Hamza", "hamza@gmail.com", 27)
# output2 = StudentClass("Abdullah", "abdullah@gmail.com", 56)
# print(output.__dict__)
# print(output2.__dict__)

# # Functional Programming
# studentData = {
#     "name": "Zuhaib",
#     "email": "zuhaib@gmail.com",
# }
