from src.voice_assistant import VoiceAssistant

class Siri(VoiceAssistant):
    def __init__(self):
        super().__init__("siri")
    def greet(self):
        return f"hello,i am {self.name}.how may i help you"

class Alexa(VoiceAssistant):
    def __init__(self):
        super().__init__("Alexa")
    def greet(self):
        return f"hello,i am {self.name}.how may i help you"

class HeyGoogle(VoiceAssistant):
    def __init__(self):
        super().__init__("heygoogle")

    def greet(self):
        return f" hello,i am {self.name}. how may i help you"