# как запускать
1. c [https://www.kaggle.com/datasets/usdot/flight-delays?resource=download](https://www.kaggle.com/datasets/usdot/flight-delays?resource=download) скачать датасет - 3 csv файла положить в data/
2. установить `pip install flask`
3. запустить `python migrations.py`
  
# консольный интерфейс
запустить `python main.py`

# веб интерфейс
запустить `python app.py`

# добавлено на уроке 2026-12-03
1. шаблон `templates\index.html`
2. `app.py`
3. функция `find_fligts_filters` в `database.py`

# ДЗ
0. прочитать добавленный код. использовать код из этого репозитория или добавить аналогичный код в свой проект.
1. отобразить получаемые из БД данные в таблице
2. добавить пагинацию (страницы) с помощью [OFFSET и LIMIT](https://sql-academy.org/ru/guide/limit)
