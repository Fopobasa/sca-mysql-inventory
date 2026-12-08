# Инвентаризация клиента MySQL
Учебная CLI выводит версии Python-пакетов и типы полей, известные драйверу PyMySQL. Для отчёта достаточно локальных метаданных. Подключение к серверу БД не требуется.

    python -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python app.py --output inventory.html

Windows PowerShell: используйте .\.venv\Scripts\python.exe. Выходной файл можно открыть в браузере.
