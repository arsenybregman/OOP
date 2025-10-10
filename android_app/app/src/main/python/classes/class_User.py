from sqlite3 import SQLITE_ERROR

import class_Main, Querylist


class User(class_Main.MainClass):
    def __init__(self, user_id:str=None, input_mail:str=None, input_password:str=None):
        super().__init__(user_id)
        self.password = None
        self.surname = None
        self.name = None
        self.mail = None
        if self.id == None:
            self.enter(input_mail, input_password)

    def declare(self, res:list):
        self.name = res[1]
        self.surname = res[2]
        self.password = res[3]
        self.mail = res[4]

    def enter(self, input_login, input_password):
        try:
            query = Querylist.SelectIf('user', ['login', 'password'], [input_login, input_password])
            res = query.execute()
            self.declare(res[1:])
        except SQLITE_ERROR:
            print('Error')
            return -1

    def to_dict(self) ->dict:
        return {'user_id': self.id, 'name': self.name, 'surname': self.surname, 'password': self.password, 'mail': str}

    def __str__(self):
        return f"{self.id}, {self.name}, {self.surname}, {self.password}, {self.mail}"
