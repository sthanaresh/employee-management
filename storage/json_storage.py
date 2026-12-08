import json
from pathlib import Path

from models.full_time_employee import FullTimeEmployee
from models.part_time_employee import PartTimeEmployee
from models.freelancer import Freelancer
from config import settings


class JsonStorage:
    def __init__(self, file_path=settings.storage_path):
        self.file_path = Path(file_path)

    def save_changes(self, employees):
        data = []

        for employee in employees:
            data.append(employee.__dict__)

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_data(self):
        if not self.file_path.exists():
            return []

        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        objects = []

        for item in data:
            if "annual_salary" in item:
                cls = FullTimeEmployee

            elif "hourly_rate" in item:
                cls = PartTimeEmployee

            elif "project_rate" in item:
                cls = Freelancer

            else:
                raise ValueError("Unknown employee type")

            obj = cls(**item)
            objects.append(obj)

        return objects
