from android_app.app.src.main.python.classes.class_Main import MainClass


class Test(MainClass):
    def __init__(self, test_id):
        super().__init__(test_id)
        self.id = None
        self.time_start = None
        self.time_end = None

    def declare(self, res:list):
        self.id = res[0]
        self.time_start = res[1]
        self.time_end = res[2]

    def to_dict(self) ->dict:
        return {'test_id': self.id, 'time_start': self.time_start, 'time_end': self.time_end}