# UML — диаграмма классов

```mermaid
classDiagram
    class Teacher {
        -int __teacher_id
        -str __surname
        -str __first_name
        -str __patronymic
        -str __phone
        -int __work_experience
        +__init__(teacher_id, surname, first_name, patronymic, phone, work_experience)
        +__init__(data: str)
        +short_info() str
        +teacher_id : int (property)
        +validate_teacher_id(value)$
        +surname : str (property)
        +validate_surname(value)$
        +first_name : str (property)
        +validate_first_name(value)$
        +patronymic : str (property)
        +validate_patronymic(value)$
        +phone : str (property)
        +validate_phone(value)$
        +work_experience : int (property)
        +validate_work_experience(value)$
        +__str__() str
        +__repr__() str
        +__eq__(other) bool
    }
    class ShortTeacher {
        -int __teacher_id
        -str __short_name
        -str __phone
        +__init__(teacher_id, short_name, phone)
        +teacher_id : int (property)
        +validate_teacher_id(value)$
        +short_name : str (property)
        +validate_short_name(value)$
        +phone : str (property)
        +validate_phone(value)$
        +__str__() str
        +__repr__() str
        +__eq__(other) bool
    }
    class TeacherMapper {
        +to_short(teacher) ShortTeacher$
    }
    class validators {
        <<module>>
        +validate_integer(value, field_name, minimum)
        +validate_name(value, field_name)
        +validate_person_name(value, field_name)
        +validate_phone(value)
        +validate_short_name(value)
        +normalize_phone(value) str
        +format_short_name(surname, first_name, patronymic) str
    }
    TeacherMapper ..> Teacher : reads
    TeacherMapper ..> ShortTeacher : creates
    TeacherMapper ..> validators : uses
    Teacher ..> validators : uses
    ShortTeacher ..> validators : uses
```

`-` — приватное поле; `+` — публичный член; `$` — статический метод. Свойства имеют геттер и сеттер. Пунктир — зависимость, не наследование.
