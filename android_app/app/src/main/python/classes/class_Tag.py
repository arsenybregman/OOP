import class_Main


class Tag(class_Main.MainClass):
    def __init__(self, tag_id):
        super().__init__(tag_id)
        self.theme = None
        self.description = None

    def declare(self, res:list):
        self.theme = res[1]
        self.description = res[2]

    def to_dict(self):
        return {'tag_id': self.id, 'theme': self.theme, 'description': self.description}

    def __str__(self):
        return f"""Код темы {self.id}\n{self.theme}\n{self.description}"""