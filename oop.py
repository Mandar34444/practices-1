s'''
class Student:
    name="Karan"
s1=Student()
print(s1.name)

s2=Student()
print(s2.name)

class Car:
    color="Blue"
    brand="Suzuki"
c1=Car()
print(c1.color)
print(c1.brand)
'''
'''
class Student:
    collage_name="MIT collage"
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        print("Adding a new student in database")
    def welcome(self):
        print("Wlcome Student",self.name)
    def get_maarks(self):
        return self.marks
        
s1=Student("kedar",98)
print(s1.name,s1.marks)

s2=Student("Mandar",99)
print(s2.name,s2.marks)

print(Student.collage_name)
print(Student.collage_name)
print(s1.get_maarks())
s1.welcome()
'''
'''
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def avrage(self):
        sum=0
        for val in self.marks:
            sum +=val
        print("hii",self.name,"your avg score is",sum/3)

s1=Student("Mandar",[98,97,94])

s2=Student("kedar",[98,89,100])

s3=Student("Mangesh",[98,99,97])

s1.avrage()
s2.avrage()
s3.avrage()

'''
        









































