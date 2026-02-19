class VoiceAssistant:
    def __init__(self,name:str):
        if not isinstance(name,str):
            raise ValueError("the name should not be empty string")
        self.name=name
    def display(self):
        print(f"the {self.name} is activated")
        print(f"the {self.name} is set temparature {self.set_temparature()}")
        print(f"{self.name} is greeted")

    def wake_word(self):
        return f'{self.name} activated'

    def set_temparature(self,temp:int):
        if not isinstance(temp,int):
            raise ValueError("Temp must be integer")
        if temp <10 or temp >35:
            raise ValueError("temp is in between 10 t0 35")
        self.temp=temp
        return f"{self.name} set temparature to {self.temp}"

    def display(self):
        print(f"the {self.name} is activated")
        print(f"the {self.name} is set temparature {self.temp}")
        print(f"{self.name} is greeted")


