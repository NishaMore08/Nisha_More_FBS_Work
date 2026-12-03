from SY import SYMARKS
from TY import TYMARKS

Sy=SYMARKS(80,35,26)
Ty=TYMARKS(23,11)

class Student:
    total=0
    def __init__(self,rollno,name):
        self.rollno=rollno
        self.name=name
        
    def calGrade(self):
        Student.total=Sy.Computer_Total+Ty.Practical
        if(Student.total>=70):
            print('Grade:A')
        elif(Student.total>=60):
            print('Grade:B')
        elif(Student.total>=50):
            print('Grade:C')
        elif(Student.total>=40):
            print('Grade:Pass')
        else:
            print('Grade:Fail')

S1=Student(1,'Nisha')
S1.calGrade()