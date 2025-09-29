import class_Main


class TagTask(class_Main.MainClass):
    def __init__(self, TT_id):
        super().__init__(TT_id)
        res = self.get_data('Tag_Task', ['id'])
        self.task_id = res[1]
        self.tag_id = res[2]