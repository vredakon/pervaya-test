1. Установка зависимостей происходит через команду: pip install -r requirments.txt
2. Для настройки базы данных необоходимо установить PostgreSQL, либо установить Docker и через него скачать образ Postgres с помощью команды: 
docker pull postgres
Далее запустить postgresql на прямую(если через docker, то docker run)
Затем с помощью pgAdmin4 или psql создать базу данных командой: 
CREATE DATABASE <Название_базы_данных>;
После в файле settings.py указать имя базы данных (pervaya_test), имя пользователя (postgres), пароль (password), ip-адрес(127.0.0.1) и порт (5432), в скобках указаны значения по умолчанию
Последний шаг создать и применить миграции командой: 
python manage.py makemigrations cash_flow
python manage.py migrate cash_flow
3. Наконец запустить веб-сервис с помощью команды:
python manage.py runserver