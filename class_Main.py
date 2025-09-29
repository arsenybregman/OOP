import Querylist


class MainClass:
    def __init__(self, class_id, **insert_data:None):
        if class_id == -1:
            self.new_raw(insert_data['table'], insert_data['column'], insert_data['value'])
        else:
            self.id = class_id

    def declare(self, res:list):
        pass

    def get_data(self, table, columns: list):
        query = Querylist.SelectIf(table, columns, [self.id])
        res = query.execute()
        self.declare(res[0])

    def new_raw(self, table, column, value):
        query = Querylist.Insert(table, column, value)
        self.id = query.execute()
        self.declare(value)
