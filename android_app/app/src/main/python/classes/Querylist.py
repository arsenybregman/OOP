import sqlite3


class Query:
    def __init__(self):
        self.text=''

    def execute(self):
        try:
            return self.process()
        except sqlite3.Error as error:
            print("Fail to execute query", error)
        return -1

    def process(self):
        conn = sqlite3.connect('../../../../../../database/math_tasks.db')
        cursor = conn.cursor()
        cursor.execute(self.text + ';').fetchall()
        conn.close()


class Select(Query):
    def __init__(self, table):
        super().__init__()
        self.text = f'''SELECT * FROM {table}'''

    def process(self)->list:
        conn = sqlite3.connect('../../../../../../database/math_tasks.db')
        cursor = conn.cursor()

        res = cursor.execute(self.text + ';').fetchall()
        conn.close()

        return res


class SelectIf(Select):
    def __init__(self, table, column:list, value:list):
        super().__init__(table)
        self.text += ' WHERE '
        for x, y in zip(column, value):
            self.text += f'{x} == '
            if type(y) == str:
                self.text += f"'{y}'"
            else:
                self.text += f"{y}"
            if x == column[-1]:
                pass
            else:
                self.text += ' and '


class Insert(Query):
    def __init__(self, table, column:list, value:list):
        super().__init__()
        self.text = f'''INSERT INTO {table} ('''
        line = '('
        for x, y in zip(column, value):
            self.text += f'{x}'
            if type(y) == str:
                line += f"'{y}'"
            else:
                line += f"{y}"
            if x == column[-1]:
                self.text += ')'
            else:
                self.text += ', '
        self.text += ' VALUES '
        self.text += line

    def process(self)->int:
        conn = sqlite3.connect('../../../../../../database/math_tasks.db')
        cursor = conn.cursor()
        cursor.execute(self.text + ';').fetchall()
        conn.close()
        return cursor.lastrowid
