# Домашнее задание 1.1 — Основы терминала

## Задание 1

Подключение к VPS на REG.RU по SSH (см. [инструкцию](https://github.com/netology-code/py-homeworks-web/blob/new/1.1-console/README.md)).

**Результат для сдачи:** скриншот терминала после успешного входа на сервер (`ssh имя_пользователя@ip_сервера`).

На Windows рекомендуется WSL 2; в PowerShell/OpenSSH клиент также доступен:

```powershell
ssh username@your_server_ip
```

## Задание 2* (необязательное)

Файл `ssh_config_example` — шаблон для `~/.ssh/config` (Linux/macOS/WSL) или `C:\Users\<user>\.ssh\config` (Windows OpenSSH).

После `ssh-copy-id` (или ручного добавления ключа) подключение:

```bash
ssh my-reg-vps
```

Скриншот задания 1 положите в каталог `screenshots/` (например `screenshots/ssh-connected.png`) перед пушем в GitHub.