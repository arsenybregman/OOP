import class_Main


class TagUser(class_Main.MainClass):
    def __init__(self, TG_id, tag_id, user_id, counter, amount):
        super().__init__(TG_id)
        res = self.get_data('Tag_User', ['id'])
        self.tag_id = res[1]
        self.user_id = res[2]
        self.counter = res[3]
        self.amount = res[4]

    @property
    def success_rate(self)->float:
        return self.counter / self.amount