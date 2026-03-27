import json
from typing import Iterable

from pb_utils.file_handlers.base import FileReader, FileWriter


class JSONLFileReader(FileReader):
    extension = '.jsonl'

    def read(self) -> Iterable[dict]:
        with open(self.file_path, 'r') as file:
            for i, line in enumerate(file):
                if self.limit is not None and i >= self.limit:
                    break
                yield json.loads(line)


class JSONLFileWriter(FileWriter):
    extension = '.jsonl'

    def write(self, data: Iterable[dict]) -> None:
        with open(self.file_path, 'w') as file:
            for item in data:
                file.write(json.dumps(item) + '\n')
