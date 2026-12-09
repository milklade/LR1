

# ER-модель предметной области



## Тема

Курсы повышения квалификации.



## Описание

База данных предназначена для хранения информации о преподавателях, учебных группах, предметах и распределении учебной нагрузки.



## ER-диаграмма



```mermaid

erDiagram

    Teacher ||--o{ TeachingLoad : conducts

    StudentGroup ||--o{ TeachingLoad : receives

    Subject ||--o{ TeachingLoad : includes



    Teacher {

        int teacher_id PK

        string surname

        string first_name

        string patronymic

        string phone

        int work_experience

    }



    StudentGroup {

        int group_id PK

        string group_name

        string specialty

        string department

        int student_count

    }



    Subject {

        int subject_id PK

        string subject_name

    }



    TeachingLoad {

        int load_id PK

        int teacher_id FK

        int group_id FK

        int subject_id FK

        string lesson_type

        int hours

        decimal hourly_rate

    }

```



## Описание таблиц



### 1. Teacher — преподаватели

Хранит анкетные данные преподавателей и стаж работы.



Первичный ключ: teacher_id.



### 2. StudentGroup — учебные группы

Хранит название группы, специальность, отделение и количество студентов.



Первичный ключ: group_id.



### 3. Subject — предметы

Хранит названия учебных предметов.



Первичный ключ: subject_id.



### 4. TeachingLoad — учебная нагрузка

Хранит сведения о распределении занятий: преподавателе, группе, предмете, типе занятия, количестве часов и оплате за час.



Первичный ключ: load_id.



Внешние ключи:

- teacher_id → Teacher.teacher_id

- group_id → StudentGroup.group_id

- subject_id → Subject.subject_id



## Связи между таблицами



- Teacher и TeachingLoad — один ко многим.

- StudentGroup и TeachingLoad — один ко многим.

- Subject и TeachingLoad — один ко многим.



Таблица TeachingLoad связывает преподавателей, учебные группы и предметы.



## Обоснование выбора основной сущности



Для дальнейших лабораторных работ выбрана сущность Teacher.



Она является самостоятельной сущностью и содержит шесть полей. StudentGroup содержит пять полей, Subject — два поля.



TeachingLoad является зависимой ассоциативной сущностью, поэтому не рассматривается как кандидат на главную самостоятельную сущность.




Допущение: специальность не определяет отделение однозначно; иначе нужна отдельная таблица для устранения транзитивной зависимости. Телефон преподавателя считается уникальным в рамках данной модели.
