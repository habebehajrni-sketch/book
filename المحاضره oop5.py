class student:
     def __init__(self,name,age,grade):
         self.name=name
         self.age=age
         self.grade=grade
     def greet(self):
         print(f"hello,my name is {self.name} I am {self.age}years oLd and grade is {self.grade}")
s1=student("Ail",20,"A")
s2=student("mhmmed",25,"B")
s1.greet()
s2.greet()          
