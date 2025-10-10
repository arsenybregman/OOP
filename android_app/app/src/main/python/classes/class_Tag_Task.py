import class_Main


class TagTask(class_Main.MainClass):
    def __init__(self, TT_id):
        super().__init__(TT_id)
        self.task_id = None
        self.tag_id = None

    def declare(self, res:list):
        self.task_id = res[1]
        self.tag_id = res[2]

    def to_dict(self) ->dict:
        return {'id': self.id, 'task_id': self.task_id, 'tag_id': self.tag_id}