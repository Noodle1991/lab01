ПДФ Lab6_фотокарточки.pdf содержит Фотофиксацию выполнения лабораторной  



# Лаб. 06 · Аудит безопасности Docker

![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![CIS](https://img.shields.io/badge/CIS-1.6.0-555555)
![Trivy](https://img.shields.io/badge/Trivy-1904DA)
![AppSec](https://img.shields.io/badge/Course-AppSec-D51A1A)

## Цель

Проверить настройки Docker по CIS Docker Benchmark и найти известные уязвимости в образах с помощью Trivy.

## Стенд

Основной проект: Nginx, минимальный HTTP-сервис на Python и PostgreSQL. В архиве задания отсутствовали app/app.py и db/init.sql, поэтому используется демонстрационный HTTP-сервис. Он не выполняет запросы к БД. Второй проект — отдельный изолированный Nginx без SSH и доступа к ресурсам хоста.

Исходные небезопасные конфигурации анализируются отдельно без запуска. В исправленных файлах исключены privileged, host namespaces, docker.sock и монтирование корня хоста. Порты веб-сервисов доступны только на localhost; PostgreSQL не публикуется. Секреты и результаты аудита хранятся локально.

## Запуск

```bash
mkdir -p secrets
(umask 077; test -s secrets/db_password.txt || openssl rand -hex 32 > secrets/db_password.txt)
chmod 600 secrets/db_password.txt
docker compose up --build -d
docker compose -p lab06-vuln -f vulnerable-app.yml up -d
```

## Проверка

```bash
curl http://127.0.0.1:8086/
curl http://127.0.0.1:8087/
docker compose ps
```

## Аудит


```bash
python3 -m venv venv
source venv/bin/activate
pip install openpyxl odfpy
./audit.sh
```

## Остановка

```bash
docker compose -p lab06-vuln -f vulnerable-app.yml down
docker compose down
```


Использовал Docker Bench Security v1.6.0 и Trivy 0.77.0.

При первом запуске Docker Bench было выполнено 117 проверок.
Итоговый Score составил 20

Основные замечания CIS:

- 4.1 — пользователь запуска PostgreSQL
- 4.5 — Docker Content Trust
- 4.6 — отсутствие HEALTHCHECK в образах
- 5.8 — опубликованные порты
- 5.12 — файловая система PostgreSQL доступна для записи
- 5.14 — политика перезапуска контейнеров

Проверки privileged, capabilities, Seccomp, сетевых пространств
имён и ресурсных ограничений были пройдены

## Меры защиты

- Исключены privileged и опасные монтирования
- Ограничены capabilities
- Используются стандартные профили безопасности
- Приложение запускается от непривилегированного пользователя
- Добавлены ограничения CPU, RAM и PID
- Настроены healthcheck
- PostgreSQL размещён во внутренней сети
- Пароль БД вынесен из YAML в secret
