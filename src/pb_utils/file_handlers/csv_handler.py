import csv
from typing import Iterable, Iterator

from pb_utils.file_handlers.base import FileReader, FileWriter


class CSVFileReader(FileReader):
    extension = '.csv'
    delimiter = ','

    def read(self) -> Iterable[dict]:
        with open(self.file_path, 'r') as file:
            reader = csv.DictReader(file, delimiter=self.delimiter)
            for i, row in enumerate(reader):
                if self.limit is not None and i >= self.limit:
                    break
                yield row


class CSVFileWriter(FileWriter):
    extension = '.csv'
    delimiter = ','

    @staticmethod
    def convert_none_as_empty_string(item: dict) -> dict:
        """Necessary to save with the DictWriter or the None value will be converted as False"""
        return {key: (value if value is not None else "") for key, value in item.items()}

    def write(self, data: Iterator[dict]) -> None:
        if not data:
            return

        first_item = next(data, None)
        if first_item is None:
            return  # Handle empty iterable

        headers = first_item.keys()

        with open(self.file_path, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=headers, delimiter=self.delimiter)
            writer.writeheader()
            writer.writerow(self.convert_none_as_empty_string(first_item))
            writer.writerows(self.convert_none_as_empty_string(row) for row in data)
