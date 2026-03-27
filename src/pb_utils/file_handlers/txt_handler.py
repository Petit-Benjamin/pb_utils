from typing import Iterable

from pb_utils.file_handlers.base import FileReader, FileWriter


class TXTFileReader(FileReader):
    extension = '.txt'

    def read(self) -> Iterable[str]:
        with open(self.file_path, 'r') as file:
            for i, line in enumerate(file):
                if self.limit is not None and i >= self.limit:
                    break
                yield line.rstrip('\n')


class TXTFileWriter(FileWriter):
    extension = '.txt'

    def write(self, data: Iterable[str]) -> None:
        with open(self.file_path, 'w') as file:
            for item in data:
                file.write(item + '\n')
