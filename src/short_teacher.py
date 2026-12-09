from .validators import (validate_integer, validate_phone,
                         validate_short_name, normalize_phone)


class ShortTeacher:
    """Независимая краткая модель преподавателя."""

    @staticmethod
    def validate_teacher_id(value):
        validate_integer(value, "ID преподавателя", 1)

    @staticmethod
    def validate_short_name(value):
        validate_short_name(value)

    @staticmethod
    def validate_phone(value):
        validate_phone(value)

    def __init__(self, teacher_id, short_name, phone):
        self.teacher_id = teacher_id
        self.short_name = short_name
        self.phone = phone

    @property
    def teacher_id(self) -> int:
        return self.__teacher_id

    @teacher_id.setter
    def teacher_id(self, value):
        self.validate_teacher_id(value)
        self.__teacher_id = value

    @property
    def short_name(self) -> str:
        return self.__short_name

    @short_name.setter
    def short_name(self, value):
        self.validate_short_name(value)
        self.__short_name = value.strip()

    @property
    def phone(self) -> str:
        return self.__phone

    @phone.setter
    def phone(self, value):
        self.validate_phone(value)
        self.__phone = value.strip()

    def __str__(self):
        return f"ID: {self.teacher_id} | {self.short_name} | {self.phone}"

    def __repr__(self):
        return (f"ShortTeacher(teacher_id={self.teacher_id!r}, short_name={self.short_name!r}, phone={self.phone!r})")

    def __eq__(self, other):
        if not isinstance(other, ShortTeacher):
            return NotImplemented
        return normalize_phone(self.phone) == normalize_phone(other.phone)
