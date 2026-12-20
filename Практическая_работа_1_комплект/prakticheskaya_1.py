from datetime import date
import json
import math
import random
import string
from pathlib import Path


# Задание 1
class Account:
    def __init__(self, surname, account_number, interest_rate, opening_date, balance):
        self.surname = surname
        self.account_number = account_number
        self.interest_rate = interest_rate
        self.opening_date = opening_date
        self.balance = balance

    def change_owner(self, new_surname):
        self.surname = new_surname

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            raise ValueError("Нельзя снять указанную сумму")
        self.balance -= amount

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть положительной")
        self.balance += amount

    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.balance += interest
        return interest

    def to_dollars(self, rubles_per_dollar):
        if rubles_per_dollar <= 0:
            raise ValueError("Курс должен быть больше нуля")
        return self.balance / rubles_per_dollar

    def __str__(self):
        return f"Счет № {self.account_number}, владелец: {self.surname}, остаток: {self.balance:.2f} руб."


def check_account():
    account = Account("Иванов", "40817810000000012345", 5, date(2024, 3, 15), 20000)
    account.deposit(3000)
    account.withdraw(2000)
    interest = account.add_interest()
    account.change_owner("Петров")
    assert account.balance == 22050
    print(account)
    print(f"Начислено процентов: {interest:.2f} руб.")
    print(f"В долларах по условному курсу 90 руб.: {account.to_dollars(90):.2f} $")


# Задание 2
class QuadraticEquation:
    def __init__(self, a, b, c):
        if a == 0:
            raise ValueError("Коэффициент a не должен быть равен нулю")
        self.a = a
        self.b = b
        self.c = c

    def solve(self):
        discriminant = self.b ** 2 - 4 * self.a * self.c
        if discriminant < 0:
            return None
        if discriminant == 0:
            root = -self.b / (2 * self.a)
            return root, root
        root1 = (-self.b + math.sqrt(discriminant)) / (2 * self.a)
        root2 = (-self.b - math.sqrt(discriminant)) / (2 * self.a)
        return root1, root2


def check_equation():
    equation = QuadraticEquation(1, -5, 6)
    roots = equation.solve()
    assert roots == (3.0, 2.0)
    print("Корни уравнения x² - 5x + 6 = 0:", roots)


# Задание 3
class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __add__(self, other):
        return ComplexNumber(self.real + other.real, self.imaginary + other.imaginary)

    def __sub__(self, other):
        return ComplexNumber(self.real - other.real, self.imaginary - other.imaginary)

    def __mul__(self, other):
        real = self.real * other.real - self.imaginary * other.imaginary
        imaginary = self.real * other.imaginary + self.imaginary * other.real
        return ComplexNumber(real, imaginary)

    def __str__(self):
        sign = "+" if self.imaginary >= 0 else "-"
        return f"{self.real} {sign} {abs(self.imaginary)}i"


def check_complex_numbers():
    first = ComplexNumber(3, 2)
    second = ComplexNumber(1, -4)
    total = first + second
    difference = first - second
    product = first * second
    assert (total.real, total.imaginary) == (4, -2)
    assert (difference.real, difference.imaginary) == (2, 6)
    assert (product.real, product.imaginary) == (11, -10)
    print("Сумма:", total)
    print("Разность:", difference)
    print("Произведение:", product)


# Задание 4
class Vector3D:
    def __init__(self, start, end):
        if len(start) != 3 or len(end) != 3:
            raise ValueError("Для вектора нужны три координаты каждой точки")
        self.start = tuple(start)
        self.end = tuple(end)

    @property
    def components(self):
        return tuple(self.end[i] - self.start[i] for i in range(3))

    def __add__(self, other):
        values = tuple(a + b for a, b in zip(self.components, other.components))
        return Vector3D((0, 0, 0), values)

    def __sub__(self, other):
        values = tuple(a - b for a, b in zip(self.components, other.components))
        return Vector3D((0, 0, 0), values)

    def dot(self, other):
        return sum(a * b for a, b in zip(self.components, other.components))

    def length(self):
        return math.sqrt(sum(value ** 2 for value in self.components))

    def angle(self, other):
        denominator = self.length() * other.length()
        if denominator == 0:
            raise ValueError("Угол с нулевым вектором не определен")
        cosine = self.dot(other) / denominator
        cosine = max(-1, min(1, cosine))
        return math.degrees(math.acos(cosine))

    def __str__(self):
        return str(self.components)


def check_vectors():
    first = Vector3D((1, 1, 1), (3, 2, 1))
    second = Vector3D((0, 0, 0), (1, 2, 2))
    assert (first + second).components == (3, 3, 2)
    assert (first - second).components == (1, -1, -2)
    assert first.dot(second) == 4
    print("Первый вектор:", first)
    print("Второй вектор:", second)
    print("Сумма:", first + second)
    print("Разность:", first - second)
    print("Скалярное произведение:", first.dot(second))
    print(f"Длина первого вектора: {first.length():.2f}")
    print(f"Угол между векторами: {first.angle(second):.2f} градусов")


# Задание 5
class PasswordManager:
    def __init__(self):
        self.generator = random.SystemRandom()

    def is_safe(self, password):
        return (len(password) >= 10
                and any(char in string.ascii_lowercase for char in password)
                and any(char in string.ascii_uppercase for char in password)
                and any(char in string.digits for char in password))

    def generate(self, length=12):
        if length < 10:
            raise ValueError("Длина пароля должна быть не меньше 10 символов")
        alphabet = string.ascii_lowercase + string.ascii_uppercase + string.digits
        password = [self.generator.choice(string.ascii_lowercase),
                    self.generator.choice(string.ascii_uppercase),
                    self.generator.choice(string.digits)]
        password.extend(self.generator.choice(alphabet) for _ in range(length - 3))
        self.generator.shuffle(password)
        return "".join(password)


def check_passwords():
    manager = PasswordManager()
    password = manager.generate()
    assert manager.is_safe(password)
    print("Сгенерированный пароль:", password)
    print("Пароль безопасный:", manager.is_safe(password))


# Задание 6
class Shape:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def move(self, dx, dy):
        self.x += dx
        self.y += dy

    def area(self):
        raise NotImplementedError


class Circle(Shape):
    def __init__(self, x, y, radius):
        super().__init__(x, y)
        self.radius = radius

    def resize(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Square(Shape):
    def __init__(self, x, y, side):
        super().__init__(x, y)
        self.side = side

    def resize(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


class Rectangle(Shape):
    def __init__(self, x, y, width, height):
        super().__init__(x, y)
        self.width = width
        self.height = height

    def resize(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


def check_shapes():
    circle = Circle(0, 0, 3)
    square = Square(1, 1, 4)
    rectangle = Rectangle(2, 2, 5, 3)
    circle.move(2, 1)
    square.resize(5)
    rectangle.move(-1, 2)
    assert round(circle.area(), 2) == 28.27
    assert square.area() == 25
    assert rectangle.area() == 15
    print(f"Площадь круга: {circle.area():.2f}; центр: ({circle.x}, {circle.y})")
    print(f"Площадь квадрата: {square.area():.2f}; положение: ({square.x}, {square.y})")
    print(f"Площадь прямоугольника: {rectangle.area():.2f}; положение: ({rectangle.x}, {rectangle.y})")


# Задание 7
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - {self.price:.2f} руб."


class ElectronicsProduct(Product):
    def __init__(self, name, price, warranty_months):
        super().__init__(name, price)
        self.warranty_months = warranty_months


class BookProduct(Product):
    def __init__(self, name, price, author):
        super().__init__(name, price)
        self.author = author


class GroceryProduct(Product):
    def __init__(self, name, price, expiration_date):
        super().__init__(name, price)
        self.expiration_date = expiration_date


class ProductGroup:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def total_cost(self):
        return sum(product.price for product in self.products)

    def show(self):
        for product in self.products:
            print(" ", product)
        print(f"Общая стоимость: {self.total_cost():.2f} руб.")


def check_products():
    basket = ProductGroup()
    basket.add_product(ElectronicsProduct("Наушники", 2500, 12))
    basket.add_product(BookProduct("Основы Python", 900, "А. Авторов"))
    basket.add_product(GroceryProduct("Чай", 350, date(2027, 6, 1)))
    assert basket.total_cost() == 3750
    basket.show()


# Задание 8
class Student:
    def __init__(self, student_id, surname, first_name, patronymic,
                 birth_date, address, phone, faculty, course, group,
                 average_grade):
        self.id = student_id
        self.surname = surname
        self.first_name = first_name
        self.patronymic = patronymic
        self.birth_date = birth_date
        self.address = address
        self.phone = phone
        self.faculty = faculty
        self.course = course
        self.group = group
        self.average_grade = average_grade

    def full_name(self):
        return f"{self.surname} {self.first_name} {self.patronymic}"

    def scholarship(self):
        if self.average_grade >= 4.5:
            return 3000
        if self.average_grade >= 4.0:
            return 2000
        return 0

    def to_dict(self):
        return {
            "id": self.id,
            "surname": self.surname,
            "first_name": self.first_name,
            "patronymic": self.patronymic,
            "birth_date": self.birth_date.isoformat(),
            "address": self.address,
            "phone": self.phone,
            "faculty": self.faculty,
            "course": self.course,
            "group": self.group,
            "average_grade": self.average_grade
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["id"], data["surname"], data["first_name"],
            data["patronymic"], date.fromisoformat(data["birth_date"]),
            data["address"], data["phone"], data["faculty"],
            data["course"], data["group"], data["average_grade"]
        )

    def __str__(self):
        return (f"{self.full_name()}, факультет: {self.faculty}, курс: {self.course}, "
                f"группа: {self.group}, средний балл: {self.average_grade}, "
                f"стипендия: {self.scholarship()} руб.")


def export_students(students, filename):
    data = [student.to_dict() for student in students]
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def import_students(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)
    return [Student.from_dict(item) for item in data]


def check_students():
    students = [
        Student(1, "Смирнова", "Анна", "Игоревна", date(2005, 4, 12), "ул. Центральная, 5", "+7-900-111-11-11", "Прикладная информатика", 3, "ПИ-31", 4.8),
        Student(2, "Кузнецов", "Илья", "Олегович", date(2004, 9, 3), "ул. Лесная, 8", "+7-900-222-22-22", "Прикладная информатика", 3, "ПИ-31", 4.2),
        Student(3, "Орлова", "Мария", "Денисовна", date(2003, 2, 21), "ул. Мира, 14", "+7-900-333-33-33", "Экономика", 2, "ЭК-21", 3.9),
        Student(4, "Васильев", "Павел", "Андреевич", date(2005, 11, 8), "ул. Садовая, 2", "+7-900-444-44-44", "Экономика", 1, "ЭК-11", 4.5),
        Student(5, "Морозова", "Елена", "Павловна", date(2002, 7, 17), "ул. Новая, 10", "+7-900-555-55-55", "Информационные системы", 4, "ИС-41", 4.6),
        Student(6, "Федоров", "Максим", "Романович", date(2006, 1, 30), "ул. Полевая, 7", "+7-900-666-66-66", "Прикладная информатика", 1, "ПИ-11", 3.7)
    ]

    faculty = "Прикладная информатика"
    print(f"Студенты факультета «{faculty}»:")
    for student in students:
        if student.faculty == faculty:
            print(" ", student.full_name())

    print("Студенты по факультетам и курсам:")
    for current_faculty in sorted({student.faculty for student in students}):
        print(" ", current_faculty)
        courses = sorted({student.course for student in students if student.faculty == current_faculty})
        for course in courses:
            names = [student.full_name() for student in students
                     if student.faculty == current_faculty and student.course == course]
            print(f"   Курс {course}: {', '.join(names)}")

    year = 2004
    print(f"Студенты, родившиеся после {year} года:")
    for student in students:
        if student.birth_date.year > year:
            print(" ", student.full_name())

    group_name = "ПИ-31"
    print(f"Студенты группы {group_name}:")
    for student in students:
        if student.group == group_name:
            print(" ", student.full_name())

    filename = Path(__file__).with_name("students.json")
    export_students(students, filename)
    loaded_students = import_students(filename)
    assert len(loaded_students) == len(students)
    assert loaded_students[0].full_name() == students[0].full_name()
    print(f"Проверен экспорт и импорт JSON: загружено {len(loaded_students)} студентов.")


def main():
    print("Задание 1. Банковский счет")
    check_account()

    print("\nЗадание 2. Квадратное уравнение")
    check_equation()

    print("\nЗадание 3. Комплексные числа")
    check_complex_numbers()

    print("\nЗадание 4. Векторы в трехмерном пространстве")
    check_vectors()

    print("\nЗадание 5. Работа с паролями")
    check_passwords()

    print("\nЗадание 6. Геометрические фигуры")
    check_shapes()

    print("\nЗадание 7. Группа товаров")
    check_products()

    print("\nЗадание 8. Работа со студентами")
    check_students()


if __name__ == "__main__":
    main()
