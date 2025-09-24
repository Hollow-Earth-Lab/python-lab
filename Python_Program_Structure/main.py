# Импорт модулей из локального пакета 'modules'
# logger.py — отвечает за логирование
# processor.py — содержит основную логику обработки
from modules import logger, processor

# Импорт стандартного модуля для работы с JSON
import json

# Функция загрузки конфигурации из JSON-файла
def load_config(path):
    # Открываем файл на чтение
    with open(path, 'r') as f:
        # Загружаем содержимое как словарь и возвращаем
        return json.load(f)

# Основная функция — точка входа программы
def main():
    # Загружаем конфигурацию из файла config/settings.json
    config = load_config('config/settings.json')

    # Инициализируем логгер, указываем путь к лог-файлу
    logger.init('logs/run.log')

    # Записываем в лог, что программа запущена
    logger.log("Запуск программы")

    # Запускаем основной процесс, передаём конфигурацию
    result = processor.run(config)

    # Логируем результат выполнения
    logger.log(f"Результат: {result}")

# Проверяем, что файл запущен напрямую, а не импортирован
if __name__ == "__main__":
    # Вызываем основную функцию
    main()
