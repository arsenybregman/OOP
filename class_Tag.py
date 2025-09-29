import class_Main


class Tag(class_Main.MainClass):
    def __init__(self, tag_id):
        super().__init__(tag_id)
        res = self.get_data('tag', ['tag_id'])
        self.theme = res[1]
        self.description = res[2]

    def declare(self, res:list):
        self.theme = res[1]
        self.description = res[2]


    def __str__(self):
        return f"""Код темы {self.id}\n{self.theme}\n{self.description}"""