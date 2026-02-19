class Student:
    def __init__(self,name:str,marks:list[int]):
        self.set_name(name)
        self.set_marks(marks)
    def get_name(self):
        return self.name
    def set_name(self,name:str):
        if not isinstance(name,str):
            raise ValueError("name must be string")
        self.name=name
    def get_marks(self):
        return self.marks
    def set_marks(self,marks:list[int]):
        if not marks:
            raise ValueError("marks list cannot be empty")
        self.marks=marks

    def get_average(self):
        total=0
        count=0
        for mark in self.marks:
            total+=mark
            count+=1
        return total/count
    def get_grade(self):
        avg=self.get_average()
        if avg >=90:
            return 'A'
        elif avg >=75:
            return 'B'
        elif avg >=50:
            return 'c'
        else:
            return "F"
