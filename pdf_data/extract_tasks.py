import pdfplumber
import re


class TaskExtract:
    def __init__(self):
        self.id = -1
        self.answer = ''
        self.source = ''
        self.theme = ''
        self.text = ''

    def __str__(self):
        return f"{self.id}\n{self.text}\n{self.answer}\n{self.source}\n{self.theme}"


def main_extr():
    with pdfplumber.open('/Users/ArsenijBregman/system_prog/OOP/pdf_data/files/number_1.pdf') as pdf:
        text = ''
        for i in range(len(pdf.pages)):
            first_page = pdf.pages[i]
            text += first_page.extract_text()

    split_text = re.split(r"\d+. Т ип ", text)
    for task_str in split_text[1:]:
        new_task = TaskExtract()
        for elem in task_str.split('\n')[1:]:
            if 'Ответ: ' in elem:
                new_task.answer = elem
            elif 'Источник: ' in elem:
                new_task.source = elem
            elif 'Раздел кодификатора ФИПИ:' in elem:
                new_task.theme = elem
            else:
                new_task.text += elem
        print('-------------------------------------------------------------')
        print(new_task)