from .validators import (validate_integer, validate_person_name, validate_phone,
                         normalize_phone, format_short_name)
import json
from multipledispatch import dispatch


class Teacher:
    """Полная модель преподавателя."""

    @staticmethod
    def validate_teacher_id(value):
        validate_integer(value, "ID преподавателя", 1)

    @staticmethod
    def validate_surname(value):
        validate_person_name(value, "Фамилия")

    @staticmethod
    def validate_first_name(value):
        validate_person_name(value, "Имя")

    @staticmethod
    def validate_patronymic(value):
        validate_person_name(value, "Отчество")

    @staticmethod
    def validate_phone(value):
        validate_phone(value)

    @staticmethod
    def validate_work_experience(value):
        validate_integer(value, "Стаж работы", 0)

    @dispatch(int, str, str, str, str, int)
    def __init__(self, teacher_id, surname, first_name, patronymic, phone, work_experience):
        self.teacher_id = teacher_id
        self.surname = surname
        self.first_name = first_name
        self.patronymic = patronymic
        self.phone = phone
        self.work_experience = work_experience

    @dispatch(str)
    def __init__(self, data):
        """Перегрузка: JSON-объект или строка с разделителем ;."""
        if data.lstrip().startswith("{"):
            values = json.loads(data)
            names = ("teacher_id", "surname", "first_name", "patronymic",
                     "phone", "work_experience")
            if not isinstance(values, dict) or set(values) != set(names):
                raise ValueError("Неверный набор полей JSON")
            self.__init__(*(values[name] for name in names))
        else:
            parts = data.split(";")
            if len(parts) != 6:
                raise ValueError("Ожидается 6 значений через ;")
            self.__init__(int(parts[0]), *parts[1:5], int(parts[5]))

    @property
    def teacher_id(self) -> int:
        return self.__teacher_id

    @teacher_id.setter
    def teacher_id(self, value):
        self.validate_teacher_id(value)
        self.__teacher_id = value

    @property
    def surname(self) -> str:
        return self.__surname

    @surname.setter
    def surname(self, value):
        self.validate_surname(value)
        self.__surname = value.strip()

    @property
    def first_name(self) -> str:
        return self.__first_name

    @first_name.setter
    def first_name(self, value):
        self.validate_first_name(value)
        self.__first_name = value.strip()

    @property
    def patronymic(self) -> str:
        return self.__patronymic

    @patronymic.setter
    def patronymic(self, value):
        self.validate_patronymic(value)
        self.__patronymic = value.strip()

    @property
    def phone(self) -> str:
        return self.__phone

    @phone.setter
    def phone(self, value):
        self.validate_phone(value)
        self.__phone = value.strip()

    @property
    def work_experience(self) -> int:
        return self.__work_experience

    @work_experience.setter
    def work_experience(self, value):
        self.validate_work_experience(value)
        self.__work_experience = value

    def short_info(self):
        name = format_short_name(self.surname, self.first_name, self.patronymic)
        return f"ID: {self.teacher_id} | {name} | {self.phone}"

    def __str__(self):
        return (f"Преподаватель: {self.surname} {self.first_name} {self.patronymic}\n"
                f"ID: {self.teacher_id}\nТелефон: {self.phone}\n"
                f"Стаж работы: {self.work_experience} лет")

    def __repr__(self):
        return (f"Teacher(teacher_id={self.teacher_id!r}, surname={self.surname!r}, first_name={self.first_name!r}, patronymic={self.patronymic!r}, phone={self.phone!r}, work_experience={self.work_experience!r})")

    def __eq__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return normalize_phone(self.phone) == normalize_phone(other.phone)
