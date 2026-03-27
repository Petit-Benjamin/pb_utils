from typing import Iterable, Optional

from pb_utils.file_handlers.base import FileReader


class FileReaderAggregator(FileReader):

    def __init__(self, file_readers: Iterable[FileReader], limit: Optional[int] = None):
        self.file_readers = file_readers
        self.limit = limit

    def read(self) -> Iterable[dict]:
        count = 0
        for file_reader in self.file_readers:
            for line in file_reader.read():
                if self.limit is not None and count >= self.limit:
                    break
                yield line
                count += 1
