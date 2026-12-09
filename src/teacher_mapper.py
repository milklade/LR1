from .teacher import Teacher
from .short_teacher import ShortTeacher
from .validators import format_short_name


class TeacherMapper:
    @staticmethod
    def to_short(teacher):
        if not isinstance(teacher, Teacher):
            raise TypeError("Ожидается Teacher")
        return ShortTeacher(teacher.teacher_id,
                            format_short_name(teacher.surname, teacher.first_name,
                                              teacher.patronymic), teacher.phone)
