# Weather Telemetry — система сбора и анализа данных

Проект представляет собой простую end-to-end систему сбора,
хранения и анализа данных, имитирующую работу погодной станции.

Система автоматически генерирует осмысленные погодные данные,
сохраняет их в базе данных PostgreSQL и предоставляет возможность
анализа и визуализации данных с помощью Redash.

---

## Архитектура системы

Система состоит из следующих компонентов:

- PostgreSQL — хранение погодных событий
- Python Generator — генерация погодных данных в реальном времени
- Redash — аналитика, визуализации и дашборды
- Jupyter Notebook — интерактивный анализ данных
- Docker Compose — запуск всей системы одной командой

---

## Генерируемые данные

Каждое погодное событие содержит следующие поля:

- recorded_at — время фиксации события
- station_id — идентификатор погодной станции
- temperature_c — температура воздуха (°C)
- humidity_pct — влажность (%)
- pressure_hpa — атмосферное давление (гПа)
- wind_speed_mps — скорость ветра (м/с)
- wind_dir_deg — направление ветра (градусы)
- condition — погодные условия (clear, cloudy, rain, snow, fog, storm)

Данные генерируются автоматически с реалистичными значениями
и записываются в базу данных с заданной периодичностью.

---

## Запуск проекта

### Требования

- Docker
- Docker Compose

### Запуск

Для запуска всей системы выполните команду:

docker-compose up -d --build

После запуска:

- PostgreSQL будет инициализирован автоматически
- генератор данных начнёт запись событий в базу данных
- Redash и Jupyter Notebook станут доступны через веб-браузер

---

## Redash

Redash доступен по адресу:

http://localhost:5001

### Подключение базы данных

В интерфейсе Redash необходимо создать источник данных PostgreSQL
со следующими параметрами:

- Host: events-db
- Port: 5432
- Database: weather
- User: weather
- Password: weather

---

## Jupyter Notebook

Jupyter Notebook используется для интерактивного анализа данных
и выполнения произвольных SQL-запросов к базе данных.

Jupyter доступен по адресу:

http://localhost:8888/?token=weather

В ноутбуках можно:
- загружать данные из PostgreSQL
- выполнять агрегации и фильтрацию
- строить графики и проводить первичный анализ данных

Примеры кода для подключения к базе данных и анализа
приведены в папке `notebooks/`.

<img width="1470" height="875" alt="Снимок экрана 2026-01-22 в 15 53 35" src="https://github.com/user-attachments/assets/b1d93895-14bb-4545-9e9f-84f2e3b3418c" />

---

## SQL-запросы для визуализаций

### Средняя температура во времени

SELECT
  date_trunc('minute', recorded_at) AS minute,
  AVG(temperature_c) AS avg_temperature
FROM weather_events
GROUP BY minute
ORDER BY minute;

---

### Распределение погодных условий

SELECT
  condition,
  COUNT(*) AS events_count
FROM weather_events
GROUP BY condition
ORDER BY events_count DESC;

---

### Средняя скорость ветра по погодным условиям

SELECT
  condition,
  AVG(wind_speed_mps) AS avg_wind_speed
FROM weather_events
GROUP BY condition
ORDER BY avg_wind_speed DESC;

---

### Среднее атмосферное давление во времени

SELECT
  date_trunc('minute', recorded_at) AS minute,
  AVG(pressure_hpa) AS avg_pressure
FROM weather_events
GROUP BY minute
ORDER BY minute;

---

## Дашборд

На основе приведённых выше запросов в Redash создан дашборд
Weather Overview, который включает:

- динамику средней температуры
- распределение погодных условий
- анализ скорости ветра
- изменение атмосферного давления

<img width="1470" height="876" alt="Снимок экрана 2026-01-22 в 13 42 52" src="https://github.com/user-attachments/assets/358c8d85-b4ac-4445-a1f0-f0463e08f455" />

Дашборд обновляется в реальном времени
по мере поступления новых данных от генератора.

---

## Автор

Проект выполнен в рамках учебного задания
«Мини-система сбора и анализа данных».
Мирошниченко Захар Александрович
Б9123-09.03.03
