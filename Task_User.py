import class_Task


class Task_User:
    def __init__(self, TU_id, user_id, task_id, time, test_id, user_answer):
        self.id = TU_id
        self.user_id = user_id
        self.task_id = task_id
        self.time = time
        self.test_id = test_id
        self.user_answer = user_answer
