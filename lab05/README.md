ПДФ Lab1_фотокарточки.pdf содержит Фотофиксацию выполнения лабораторной  


# Лабораторная 5 - Docker

![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python)
![AppSec](https://img.shields.io/badge/Course-AppSec-D51A1A)

## Аудит исходного Dockerfile

| Проверка | Результат |
|---|---|
| Базовый образ | Официальный python:3.11-slim |
| Закрепление версии | Указан тег 3.11-slim, digest не закреплён |
| Multi-stage build | Используется два этапа |
| USER | Отсутствует, приложение запускается от root |
| COPY | Копируются отдельные необходимые файлы |
| .dockerignore | Изначально отсутствует |
| Секреты | В исходном Dockerfile не обнаружены |
| Версии библиотек | Flask 2.2.3 и Requests 2.28.1 закреплены |

## Выявленные недостатки

- Контейнер запускается от root
- Отсутствует .dockerignore
- Базовый образ закреплён только тегом.
- Транзитивные зависимости не закреплены
- Версии библиотек проверить на актуальность

## Сравнение образов

| Образ | Размер |
|---|---:|
| hello-before-ignore | 170 МБ |
| hello-after-ignore | 170 МБ |
| hello-multistage | 188 МБ |
| hello-singlestage | 183 МБ |

После добавления .dockerignore размер образа не изменился,
поскольку в Dockerfile копируются конкретные файлы.

Single-stage образ получился меньше multi-stage, поскольку
в итоговом multi-stage образе дополнительно хранятся wheel-пакеты

## Docker Hub

https://hub.docker.com/r/apbyz/hello-appsec-world

## Docker Compose

Проект состоит из двух сервисов:

- server — HTTP-сервер на Flask
- client — клиент, отправляющий HTTP-запросы к серверу

Контейнеры находятся в общей bridge-сети app_net.
Клиент обращается к серверу по имени сервиса.

### Сборка и запуск

```bash
docker compose up --build -d
```

### Проверка

```bash
docker compose ps -a
docker compose logs client
curl http://localhost:8000
curl http://localhost:8000/api
```

### Остановка

```bash
docker compose down
```

## Внесённые изменения

- Добавлен .dockerignore
- Подключён скрипт из первой лабораторной работы
- Добавлена библиотека Rich
- Настроен запуск приложений от пользователя app
- Добавлен маршрут /api для получения JSON
- Настроен healthcheck сервера
- Клиент запускается после готовности сервера
- Порт сервера опубликован на локальном интерфейсе

## Возникшие проблемы

При запуске контейнеров от пользователя app возникла ошибка
Permission denied. Исходные файлы имели права 600 и после
копирования принадлежали root

Проблема устранена с помощью COPY --chmod=644.
Возвращать запуск приложения от root не потребовалось.

## Вывод

В ходе работы изучил сборку, запуск и хранение Docker-образов,
работу контейнеров, сетевое взаимодействие, namespaces и cgroups.
Настроил взаимодействие двух сервисов через Docker Compose
и запуск приложений от непривилегированного пользователя
