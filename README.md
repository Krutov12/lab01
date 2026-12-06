# lab01 — Git: окружение и первый коммит

![macOS](https://img.shields.io/badge/macOS-ARM64-111111?logo=apple&logoColor=white)
![Git](https://img.shields.io/badge/Git-2.50.1-F05032?logo=git&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.9-3776AB?logo=python&logoColor=white)
![GnuPG](https://img.shields.io/badge/GnuPG-signed-4B8BBE)

Лабораторная работа курса AppSec: подписанные коммиты, ветки `patch1` и `patch2`, merge и rebase с разрешением конфликта.

## Состав

```text
lab01
├── README.md
├── hello.py
└── typersteel.py
```

`hello.py` в финале — CLI на Typer. `typersteel.py` — тот же эталон после правки code style.
Виртуальное окружение `.venv` в репозиторий не входит.

## Запуск

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install typer
python hello.py --help
```

## Обвязка

В корне: `LICENSE` (MIT, 2026, Крутов Алексей), `NOTICE`, `SECURITY.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`.

## Проверка

```bash
source .venv/bin/activate && python hello.py Krutov
```
