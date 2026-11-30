# Инструкция по эксплуатации
## 1. Получение проекта
Рабочая папка: домашний каталог Ubuntu
git clone https://github.com/nastyapluzhnik05-boop/Repository_-01_-04.git
cd Repository_-01_-04/УП01/AI_agent
Результат: открыта папка проекта

## 2. Проверка Docker
sudo docker --version
sudo docker compose version
sudo systemctl status docker --no-pager
Результат: Docker и Compose установлены, служба Docker работает

## 3. Настройка .env
Рабочая папка: корень проекта
cp .env.example .env
nano .env
Указать собственные значения GIGACHAT_CREDENTIALS и GIGACHAT_SCOPE
Результат: создан локальный файл настроек

## 4. Сборка образа
Рабочая папка: корень проекта
sudo docker compose build
Результат: образ агента успешно собран

## 5. Запуск агента
sudo docker compose run --rm agent
Результат: запускается помощник по выбору подарков

## 6. Завершение работы
Для завершения работы агента использовать "выход"
sudo docker compose down
Результат: работа контейнеров остановлена

## 7. Повторная сборка
После изменения исходного кода выполнить:
sudo docker compose build
sudo docker compose run --rm agent
Результат: агент запускается с обновлённым кодом