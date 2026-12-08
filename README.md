# как запускать
1. c [https://drive.google.com/drive/folders/1Z4U0_Fq9zTPjrWnc8BZormco1XUKPcg2?usp=drive_link](https://drive.google.com/drive/folders/1Z4U0_Fq9zTPjrWnc8BZormco1XUKPcg2?usp=drive_link) скачать датасет - 3 csv файла положить в data/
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

# добавлено на уроке 2026-12-08
1. пагинация (разделение на страницы)
2. кол-во найденных рейсов и кол-во страниц

# ДЗ
1. выпадающий список для настройки количества результатов

![per_page](per_page.png)

2. выпадающий список для перехода на любую доступную страницу

![page_select](page_select.png)

3. на последней странице не должна работать кнопка перехода на следующую страницу
