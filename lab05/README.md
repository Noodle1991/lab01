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
