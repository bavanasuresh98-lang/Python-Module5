# Destructor in Python
class Demo:
    def __init__(self):
        self.status = "Alive"
        print("Status:", self.status)

    def __del__(self):
        print("Destructor called: Object is being destroyed")


obj = Demo()
del obj
