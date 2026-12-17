import datetime
from enum import Enum
import os

from aocd import get_data
from cookiecutter.main import cookiecutter

current_time = datetime.datetime.now()
current_day = current_time.day
current_year = current_time.year

day = int(input(f"Which day? ({current_day}): ").strip() or current_day)
year = int(input(f"Which year? ({current_year}): ").strip() or current_year)
language = str(input("Which language? ('python', 'ruby'): ").strip() or "python")

class LanguageEnum(Enum):
    PYTHON = "python"
    RUBY = "ruby"

try:
    input_data = get_data(day=int(day), year=int(year))
    folder_name = os.path.join("day_" + str(day))
    file_name = "input.txt"

    directory = os.path.join("year", str(year), language)
    file_path = os.path.join(directory, file_name)

    # Create full path
    year_folder = os.path.join("year", str(year))
    if not os.path.exists(year_folder):
        os.mkdir(year_folder)

    if not os.path.exists(directory):
        os.mkdir(directory)

    # Create project from the cookiecutter-pypackage/ template
    match language:
        case LanguageEnum.PYTHON.value:
            cookiecutter("folder-template/python", extra_context={"folder_name": folder_name})
        case LanguageEnum.RUBY.value:
            cookiecutter("folder-template/ruby", extra_context={"folder_name": folder_name})
        case _:
            print("Wrong choice for language")
    os.rename(folder_name, directory)

    with open(file_path, "w+") as f:
        f.write(input_data)

except Exception as e:
    print(e)
