class bird():
    def __init__(self):
        print("Bird is ready")
    def swim(self):
        print("Swim faster")
    def whoisthis(self):
        print("Bird")

class penguin(bird):
    def __init__(self):
        bird.__init__(self)
        print("penguin is ready")
    def whoisthis(self):
        print("Penguin")
    def run(self):
        print("Run faster")

peggy = penguin()
peggy.whoisthis()
peggy.swim()
peggy.run()