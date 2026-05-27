class Robot:
    def __init__ (self, name, purpose):
        self.name = name
        self.purpose = purpose

    def introduce(self):
        print("Hello! I an a robot.")
        print("My name is:", self.name)
        print("My purpose is to :", self.purpose)

my_robot = Robot("Sparky", "Clean your room")
my_robot.introduce()