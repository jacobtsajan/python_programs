'''Write a simple class program for students'''


class Student:
    def __init__(self,name,classroom,DOB,address,marksheet,admissionno):
        self.name = name
        self.classroom = classroom
        self.DOB = DOB
        self.address = address
        self.marksheet = {}
        self.admissionno = admissionno

def __str__(self):
    return f"Name: {self.name}, Classroom: {self.classroom}, DOB: {self.DOB}, Address: {self.address}, Marksheet: {self.marksheet}, Admission No: {self.admissionno}"  

def updateClassroom(self,newClassroom):
    self.classroom = newClassroom

def updateadd(self,newadd):
    self.address = newadd

def addscore(self,subject,score):
    self.marksheet[subject] = score
    



