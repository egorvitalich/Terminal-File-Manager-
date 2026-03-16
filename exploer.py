# Сценарий работы:
# 1. Программа выводит список файлов (с расширениями .txt или .csv) и каталогов (в том числе вышестоящий каталог в виде '../').
# 2. Пользователь указывает файл для открытия или каталог для перехода.
# 3. Если выбран файл, программа выводит содержимое файла на экран. (сценарий продолжается с пункта 5).
# 4. Если выбран каталог, программа осуществляет переход в указанный каталог. (сценарий продолжается с пункта 1).
# 5. Программа выводит вопрос о продолжении работы и варианты ответа.
# 6. Если пользователь ввел exit завершить работу.


import csv
import sys
from pathlib import Path


def main():
    current_path = Path(".").absolute()
    while True:
        current_path = run(current_path)


def run(path):
    displayPath(path)
    return handleCommand(path)


def displayPath(path):
    print(path)
    print("─" * len(str(path)))
    if path != path.parent:
        print("0) ..")
    for i, subpath in enumerate(path.iterdir()):
        print(f"{i + 1}) {subpath.name}")


def handleCommand(path):
    try:
        input_command = input(">: ")
        if handleSpecialCommand(path, input_command):
            return path
        return handleFileCommand(path, input_command)
    except:
        print(f"Unknown command: {input_command}\n\n")
        return path


def handleSpecialCommand(path, command):
    match command:  # may add other commands
        case "exit":
            sys.exit()
    return False


def handleFileCommand(path, command):
    option = int(command)
    if option == 0:
        return path.parent
    elif option >= 0:
        file_index = option - 1
        file = list(path.iterdir())[file_index]
        if file.is_dir():
            return path / file
        else:
            print_file(file)
            return path


def print_file(file_path):
    ext = file_path.suffix.lower()

    if ext == '.txt':  # may add other types
        print_txt(file_path)
    elif ext == '.csv':
        print_csv(file_path)
    else:
        print(f"Unknown file extension: {ext}")


def print_txt(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        print(f.read())


def print_csv(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)


main()
