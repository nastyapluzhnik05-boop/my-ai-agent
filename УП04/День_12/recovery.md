# Резервирование и восстановление
## 1. Создание резервной копии
Резервная копия создаётся из сохранённой версии Git

В архив входят:
- main.py
- prompts.py
- requirements.txt
- Dockerfile
- compose.yaml
- .dockerignore
- .env.example
- папка certs

Не входят:
- .env
- API-ключи
- виртуальное окружение .venv
- резервные архивы

Команды:
ROOT=$(git rev-parse --show-toplevel)
mkdir -p ~/up04-backup
chmod 700 ~/up04-backup
git -C "$ROOT" archive --format=tar.gz \
-o ~/up04-backup/agent-day11.tar.gz HEAD УП01/AI_agent

Проверка архива:
tar -tzf ~/up04-backup/agent-day11.tar.gz
Результат: создан архив с файлами проекта

## 2. Восстановление
Создать отдельную папку:
RESTORE=$(mktemp -d ~/up04-restore.XXXXXX)

Распаковать архив:
tar -xzf ~/up04-backup/agent-day11.tar.gz -C "$RESTORE"

Перейти в папку проекта:
cd "$RESTORE/УП01/AI_agent"

Результат: файлы восстановлены отдельно от исходного проекта

## 3. Восстановление настроек
cp .env.example .env
nano .env
chmod 600 .env
Внести собственные значения настроек, не копируя секреты в GitHub

## 4. Проверка восстановления
sudo docker compose -p up04-restore config --quiet
sudo docker compose -p up04-restore build
sudo docker compose -p up04-restore run --rm agent
Результат: конфигурация проверена, образ собран, агент запущен

После проверки:
sudo docker compose -p up04-restore down