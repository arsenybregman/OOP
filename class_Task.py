import class_Main

class Task(class_Main.MainClass):
    def __init__(self, task_id):
        super().__init__(task_id)
        res = self.get_data('task', ['task_id'])
        self.text = res[1]
        self.number = res[2]
        self.answer = res[3]
        self.image = res[4]

    def __str__(self):
        return f'''Код задания {self.id}\nУсловие:\n{self.text}'''