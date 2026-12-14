import pickle
class Student:
    def __init__(self,rno,name,marks):
        self.rno=rno
        self.name=name
        self.marks=marks

    def getrno(self):
        return self.rno
    def setrno(self,newrno):
        self.rno=newrno

    def getname(self):
        return self.name
    def setname(self,newname):
        self.name=newname

    def getmarks(self):
        return self.marks
    def setname(self,newmarks):
        self.marks=newmarks

    def display(self):
        print(f'Roll no:{self.rno} Name:{self.name} Marks:{self.marks}')

    def __str__(self):
        return f'Roll no:{self.rno} Name:{self.name} Marks:{self.marks}'
    

s1=Student(1,'Nisha',80)
s2=Student(49,'Yuva',91)
s3=Student(3,'Rutu',84)

li=[s1,s2,s3]

def bubbleSort(li):
    size=len(li)
    for i in range(1,size):
        for j in range(0,size-i):
            if(li[j].marks>li[j+1].marks):
                li[j],li[j+1]=li[j+1],li[j]
    
bubbleSort(li)

try:
    with open('student.dat','wb+') as f:
        pickle.dump(li,f)
        f.seek(0)
        d=pickle.load(f)
        for i in d:
            print(i)
except Exception as e:
    print('Exception:',e)