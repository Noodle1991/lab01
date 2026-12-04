ПДФ Lab1_фотожабы.pdf содержит Фотофиксацию выполнения лабораторной  


[![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)](https://git-scm.com/)
[![GitHub](https://img.shields.io/badge/GitHub-Noodle1991%2Flab01-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/Noodle1991/lab01)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Typer](https://img.shields.io/badge/CLI-Typer-009688?style=flat-square)
![SSH](https://img.shields.io/badge/Auth-SSH-555555?style=flat-square)
![GPG](https://img.shields.io/badge/Signing-GPG-0093DD?style=flat-square&logo=gnupg&logoColor=white)
![GitHub CLI](https://img.shields.io/badge/GitHub_CLI-gh-181717?style=flat-square&logo=github&logoColor=white)


*************

## Цель работы

Настроить Git и GitHub, разобраться с подписью коммитов, ветками, Pull Request и разрешением конфликтов

***


SSH используется для аутентификации, GPG — для подписи коммитов. `smimesign` — альтернативный 
инструмент подписи Git-коммитов с использованием сертификатов X.509.


_______________


Для подписи использовался `git commit -S`, для отправки изменений — `git push`. 
Отметку Verified можно проверить в истории на GitHub.



__________________-

В рамках задания изменения и дополнительные комментарии в коде отправляются в один PR `patch1 -> master`.
После слияния необходимо обновить `master` и удалить `patch1`

В `patch2` изменил оформление кода. При одновременном изменении комментария 
в `master` возник конфликт во время rebase.
```text
<<<<<<< HEAD
# ещкере
=======
# добже
>>>>>>> 1e6e668 (dobze enjoyer said that dobze > gucci)
```


Для разрешения конфликта нужно оставить согласованный вариант комментария 
и удалить служебные маркеры. Команды завершения:
```bash
git add hello.py
git rebase --continue
git push --force-with-lease origin patch2
```


Rebase переносит коммиты на новую базу и меняет их SHA. 
`--force-with-lease` позволяет обновить переписанную ветку, 
не затирая неожиданные изменения на сервере












