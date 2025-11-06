import sqlite3
import os


def create_database():
    # Удаляем существующий файл БД (если нужно начать заново)
    if os.path.exists('../android_app/app/src/main/res/databse/math_tasks.db'):
        os.remove('../android_app/app/src/main/res/databse/math_tasks.db')

    # Подключаемся к базе данных
    conn = sqlite3.connect('../android_app/app/src/main/res/databse/math_tasks.db')
    cursor = conn.cursor()

    # Создаем таблицы
    cursor.executescript('''
    CREATE TABLE Tag (
        tag_id INTEGER PRIMARY KEY AUTOINCREMENT,
        theme TEXT NOT NULL,
        description TEXT
    );

    CREATE TABLE Task (
        task_id INTEGER PRIMARY KEY AUTOINCREMENT,
        text TEXT NOT NULL,
        number INTEGER NOT NULL,
        answer TEXT NOT NULL,
        image TEXT
    );

    CREATE TABLE User (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        surname TEXT NOT NULL,
        password TEXT NOT NULL
    );

    CREATE TABLE Tag_Task (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_id INTEGER NOT NULL,
        tag_id INTEGER NOT NULL,
        FOREIGN KEY (task_id) REFERENCES Task(task_id),
        FOREIGN KEY (tag_id) REFERENCES Tag(tag_id)
    );

    CREATE TABLE Tag_User (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tag_id INTEGER NOT NULL,
        user_id INTEGER NOT NULL,
        counter INTEGER DEFAULT 0,
        amount INTEGER DEFAULT 0,
        FOREIGN KEY (tag_id) REFERENCES Tag(tag_id),
        FOREIGN KEY (user_id) REFERENCES User(user_id)
    );
    ''')

    # Заполняем таблицу Tag
    tags = [
        ('Algebra', 'Solving equations and working with variables'),
        ('Geometry', 'Study of shapes, sizes, and properties of space'),
        ('Trigonometry', 'Study of triangles and trigonometric functions'),
        ('Calculus', 'Mathematics of change and motion'),
        ('Statistics', 'Collection, analysis, and interpretation of data'),
        ('Probability', 'Study of random events and likelihood'),
        ('Arithmetic', 'Basic operations with numbers'),
        ('Linear Algebra', 'Vectors, matrices, and linear transformations'),
        ('Number Theory', 'Properties and relationships of numbers'),
        ('Differential Equations', 'Equations involving derivatives')
    ]
    cursor.executemany('INSERT INTO Tag (theme, description) VALUES (?, ?)', tags)

    # Заполняем таблицу Task
    tasks = [
        ('Solve the equation: 2x + 5 = 15', 1, 'x = 5', None),
        ('Find the area of a circle with radius 5', 2, '78.54', None),
        ('Calculate the derivative of f(x) = x^2', 3, '2x', None),
        ('Solve the quadratic equation: x^2 - 5x + 6 = 0', 1, 'x=2, x=3', None),
        ('Find the value of sin(π/2)', 4, '1', None),
        ('Calculate the mean of numbers: 2, 4, 6, 8', 5, '5', None),
        ('What is the probability of rolling a 6 on a fair die?', 6, '1/6', None),
        ('Solve: 3(x + 2) = 18', 1, 'x = 4', None),
        ('Find the circumference of a circle with diameter 10', 2, '31.42', None),
        ('Integrate: ∫(2x)dx', 3, 'x^2 + C', None)
    ]
    cursor.executemany('INSERT INTO Task (text, number, answer, image) VALUES (?, ?, ?, ?)', tasks)

    # Заполняем таблицу User
    users = [
        ('John', 'Doe', 'password123'),
        ('Jane', 'Smith', 'securepass'),
        ('Robert', 'Johnson', 'mathlover'),
        ('Emily', 'Williams', 'emily2023'),
        ('Michael', 'Brown', 'mikebrown'),
        ('Sarah', 'Davis', 'sarahd'),
        ('John', 'Miller', 'davidm'),
        ('Lisa', 'Wilson', 'lisaw'),
        ('James', 'Taylor', 'james123'),
        ('Karen', 'Anderson', 'karen_a')
    ]
    cursor.executemany('INSERT INTO User (name, surname, password) VALUES (?, ?, ?)', users)

    # Заполняем таблицу Tag_Task (связи между тегами и заданиями)
    tag_task_relations = [
        (1, 1), (1, 7),  # Algebra, Arithmetic
        (2, 2),  # Geometry
        (3, 4),  # Calculus
        (4, 1),  # Algebra
        (5, 3),  # Trigonometry
        (6, 5), (6, 6),  # Statistics, Probability
        (7, 6),  # Probability
        (8, 1), (8, 7),  # Algebra, Arithmetic
        (9, 2),  # Geometry
        (10, 4)  # Calculus
    ]
    cursor.executemany('INSERT INTO Tag_Task (task_id, tag_id) VALUES (?, ?)', tag_task_relations)

    # Заполняем таблицу Tag_User (статистика пользователей по тегам)
    tag_user_stats = [
        (1, 1, 2, 10), (2, 1, 1, 5),  # John Doe: Algebra, Geometry
        (3, 2, 0, 8), (4, 2, 3, 12),  # Jane Smith: Trigonometry, Calculus
        (5, 3, 2, 15), (6, 3, 1, 9),  # Robert Johnson: Statistics, Probability
        (7, 4, 0, 7), (1, 4, 4, 20),  # Emily Williams: Arithmetic, Algebra
        (2, 5, 1, 6), (3, 5, 2, 11),  # Michael Brown: Geometry, Trigonometry
        (4, 6, 3, 14), (5, 6, 0, 8),  # Sarah Davis: Calculus, Statistics
        (6, 7, 2, 10), (7, 7, 1, 7),  # David Miller: Probability, Arithmetic
        (1, 8, 0, 12), (2, 8, 2, 9),  # Lisa Wilson: Algebra, Geometry
        (3, 9, 1, 8), (4, 9, 4, 16),  # James Taylor: Trigonometry, Calculus
        (5, 10, 0, 10), (6, 10, 3, 13)  # Karen Anderson: Statistics, Probability
    ]
    cursor.executemany('INSERT INTO Tag_User (tag_id, user_id, counter, amount) VALUES (?, ?, ?, ?)', tag_user_stats)

    # Сохраняем изменения и закрываем соединение
    conn.commit()
    conn.close()

    print("База данных успешно создана и заполнена!")


if __name__ == "__main__":
    create_database()