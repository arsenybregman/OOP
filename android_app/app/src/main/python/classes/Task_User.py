from android_app.app.src.main.python.classes.class_Main import MainClass


class Task_User(MainClass):
    def __init__(self, TU_id):
        super().__init__(TU_id)
        self.user_id = None
        self.task_id = None
        self.time = None
        self.test_id = None
        self.user_answer = None

    def declare(self, res:list):
        self.id = res[0]
        self.user_id = res[1]
        self.task_id = res[2]
        self.time = res[3]
        self.test_id = res[4]
        self.user_answer = res[5]

    def to_dict(self) ->dict:
        return {'id': self.id, 'user_id': self.user_id, 'task_id': self.task_id, 'time': self.time, 'test_id': self.test_id, 'user_answer': self.user_answer}
