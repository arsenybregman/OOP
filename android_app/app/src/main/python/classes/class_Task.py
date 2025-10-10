import class_Main

class Task(class_Main.MainClass):
    def __init__(self, task_id):
        super().__init__(task_id)
        self.text = None
        self.number = None
        self.answer = None
        self.image = None

    def declare(self, res:list):
        self.text = res[1]
        self.number = res[2]
        self.answer = res[3]
        self.image = res[4]

    def to_dict(self) ->dict:
        return {'task_id': self.id, 'text': self.text, 'answer': self.answer, 'image': self.image}

    def __str__(self):
        return f'''Код задания {self.id}\nУсловие:\n{self.text}'''