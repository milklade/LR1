import json
from src.teacher import Teacher
from src.short_teacher import ShortTeacher
from src.teacher_mapper import TeacherMapper


def main():
    print("1. Создание тремя способами")
    teacher = Teacher(1, "Иванов", "Иван", "Петрович", "+79991234567", 10)
    from_text = Teacher("1;Иванов;Иван;Петрович;+79991234567;10")
    from_json = Teacher(json.dumps(dict(teacher_id=1, surname="Иванов",
        first_name="Иван", patronymic="Петрович", phone="+79991234567",
        work_experience=10), ensure_ascii=False))
    for item in (teacher, from_text, from_json):
        print(repr(item))
    print("2. Геттеры, сеттеры и статические валидаторы")
    for name, value in [("teacher_id", 2), ("surname", "Петров"),
                        ("first_name", "Пётр"), ("patronymic", "Иванович"),
                        ("phone", "+79991234567"), ("work_experience", 12)]:
        getattr(Teacher, "validate_" + name)(value)
        print(name, getattr(teacher, name), "->", value)
        setattr(teacher, name, value)
        assert getattr(teacher, name) == value
    print("3. Ошибка валидации")
    try:
        teacher.work_experience = -1
    except ValueError as error:
        print(error)
    assert teacher.work_experience == 12
    print("4. Полная, краткая и техническая строки")
    print(str(teacher))
    print(teacher.short_info())
    print(repr(teacher))
    print("5. Маппер и краткий класс")
    short = TeacherMapper.to_short(teacher)
    print(short)
    print(repr(short))
    for name, value in [("teacher_id", 3), ("short_name", "Сидоров С. С."),
                        ("phone", "+79990000000")]:
        getattr(ShortTeacher, "validate_" + name)(value)
        setattr(short, name, value)
        print(name, getattr(short, name))
    print("6. Сравнение по телефону")
    print(teacher == from_text, teacher == from_json, teacher is from_text)
    assert teacher == from_text == from_json
    assert short != TeacherMapper.to_short(teacher)
    print("Краткие объекты с одинаковым телефоном:", short == ShortTeacher(4, "Орлов О. О.", short.phone))
    print("Демонстрация завершена.")


if __name__ == "__main__":
    main()
