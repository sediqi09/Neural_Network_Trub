# Руководство по развёртыванию

## Требования
- Python 3.9+, 8 ГБ ОЗУ, CPU (GPU опционально)
- WSL / Linux / Windows

## Установка

Выполните команды из корневой папки проекта.

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Linux / WSL

```
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Поисковый индекс

Для работы приложения нужны `artifacts/catalog.csv` и
`artifacts/catalog_embeddings.npy`. Эти готовые файлы должны входить в комплект
проекта. Если одного из них нет, восстановите его из комплекта проекта перед
запуском приложения.

## Запуск веб-интерфейса

```bash
python -m streamlit run app.py
```

Откройте адрес, показанный Streamlit (обычно `http://localhost:8501`).
При первом поиске sentence-transformers загружает модель из Hugging Face Hub,
поэтому требуется подключение к интернету. Модель работает на CPU.

## Время развёртывания с нуля
~5-8 минут (venv + pip). Первая загрузка модели зависит от скорости интернета.

## Известные проблемы
- Для загрузки модели нужен доступ к Hugging Face Hub. Без доступа первый поиск
  завершится ошибкой загрузки модели; после успешной загрузки модель кэшируется
  локально.