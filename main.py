#1
class Car:
    def __init__(self, model, year):
        self.model=model
        self.year=year
car1=Car("M5", 2022)
print(car1.model,car1.year)

#2
class Student:
    def __init__(self, name, age):
         self.name=name
         self.age=age
student1=Student("Anvar","13 yosh")
print(student1.name,student1.age)
#3
class Rectangle:
    def __init__(self, uzulik, kenglik):
         self.uzunlik=uzulik
         self.kenglik=kenglik
    def area(self):
        return self.uzulik*self.kenglik
asd=Rectangle(4,5)
print(asd)
print(asd.area)
#4
class Phone:
    def __init__(self, model, xotira):
            self.model=model
            self.xotira=xotira
phone1=Phone("iPhone","512 GB")
print(phone1.model, phone1.xotira)
#5
class BankAccount:
    def __init__(self, balance):
        self.balance=balance
        print("xisob ochildi")
    def balance(self):
        return self.balance
bank=BankAccount("800$")
print("balansingizda", bank.balance, "bor")
#6

#7
class School:
    country = 'Uzbekistan'
    def __init__(self, name, students):
        self.name=name
        self.students=students
    def __str__(self):
        return f"{self.name} chi maktab o'quvchilar soni: {self.students}" 
school1=School(127, 3000)
print(school1)
#8
class Worker:
    company="Mars"
    def __init__(self, ism, lavozim):
        self.ism=ism
        self.lavozim=lavozim
worker1=Worker("Azizbek Ergashov", "Lavozim backend teacher")
worker2=Worker("Shahriyor Adhamov", "Lavozim backend and frotend teacher")
print(worker1.ism, worker1.lavozim, worker2.ism, worker2.lavozim)
#9
class Car:
    count=0
    def __init__(self):
        Car.count +=1
car44=Car()
car44=Car()
car44=Car()
print(car44.count)
#10
# class University:
#     def __init__(self, max_students=1000):
#         self.max_students
# talaba1=University("Yo'nalish doktor")