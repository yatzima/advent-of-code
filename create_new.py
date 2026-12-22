import datetime
from enum import Enum
import os

from aocd import get_data
from cookiecutter.main import cookiecutter

class LanguageEnum(Enum):
    PYTHON = "python"
    RUBY = "ruby"

current_time = datetime.datetime.now()
current_day = current_time.day
current_year = current_time.year

day = int(input(f"Which day? ({current_day}): ").strip() or current_day)
year = int(input(f"Which year? ({current_year}): ").strip() or current_year)
language = str(input("Which language? ('python', 'ruby'): ").strip() or "python")

if language not in {lang.value for lang in LanguageEnum}:
    raise SystemExit("Wrong choice for language")

try:
    input_data = get_data(day=int(day), year=int(year))
    folder_name = os.path.join("day_" + str(day))
    file_name = "input.txt"

    directory = os.path.join("year", str(year), language)
    file_path = os.path.join(directory, folder_name, file_name)

    os.makedirs(directory, exist_ok=True)

    # Create project from the cookiecutter-pypackage/ template
    cookiecutter(
        f"folder-template/{language}",
        extra_context={"folder_name": folder_name},
        output_dir=directory,
        no_input=True,
    )

    with open(file_path, "w+") as f:
        f.write(input_data)

except Exception as e:
    print(e)
