import class_Main


class User(class_Main.MainClass):
    def __init__(self, user_id):
        super().__init__(user_id)
        self.password = None
        self.surname = None
        self.name = None
        self.get_data('user', ['user_id'])

    def declare(self, res):
        self.id = res[0]
        self.name = res[1]
        self.surname = res[2]
        self.password = res[3]

    def __str__(self):
        return f"{self.id}, {self.name}, {self.surname}, {self.password}"
