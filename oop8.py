#oop concepts:-

class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def get_avg(self):
        sum=0
        for val in self.marks:
            sum += val
        print("hii",self.name,"your avg score is",sum/3)

s1=Student("Mandar",[99,98,97])

s2=Student("Kedar",[98,96,95])

s3=Student("Mangesh",[94,93,92])

s4=Student("Archana",[90,98,92])

s1.get_avg()
s2.get_avg()
s3.get_avg()
s4.get_avg()
            
