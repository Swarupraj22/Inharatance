class Bird:
    def __init__(self):
        print("Bird is ready")

    def who_is_this(self):
        print("Bird")

    def swim(self):
        print("Swim Faster")


class penguin(Bird):
    def __init__(self):
        super().__init__()
        print("Penguin is Ready")

    def who_is_this(self):
        print("Penguin")

    def run(self):
        print("Run Faster")


obj=penguin()
obj.who_is_this()
obj.swim()
obj.run()