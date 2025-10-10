import Querylist


class MainClass:
    def __init__(self, class_id, **insert_data):
        if class_id == -1:
            self.new_raw(insert_data['table'], insert_data['column'], insert_data['value'])
        else:
            self.id = class_id

    def declare(self, res:list):
        pass

    def get_data(self, table:str, columns: list):
        query = Querylist.SelectIf(table, columns, [self.id])
        res = query.execute()
        self.declare(res)

    def new_raw(self, table:str, column:list, value:list):
        query = Querylist.Insert(table, column, value)
        self.id = query.execute()
        self.declare(value)

    def to_dict(self)->dict:
        pass
