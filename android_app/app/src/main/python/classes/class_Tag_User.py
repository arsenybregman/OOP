import class_Main


class TagUser(class_Main.MainClass):
    def __init__(self, TG_id, tag_id, user_id, counter, amount):
        super().__init__(TG_id)
        self.tag_id = None
        self.user_id = None
        self.counter = None
        self.amount = None

    def declare(self, res:list):
        self.tag_id = res[1]
        self.user_id = res[2]
        self.counter = res[3]
        self.amount = res[4]

    def to_dict(self) ->dict:
        return {'id': self.id, 'tag_id': self.tag_id, 'user_id': self.user_id, 'counter': self.counter, 'amount': self.amount}

    @property
    def success_rate(self)->float:
        return self.counter / self.amount