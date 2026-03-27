import os
from abc import ABC, abstractmethod
from typing import Iterable, Iterator, Optional


class FileReader(ABC):
    extension = ''

    def __init__(self, file_path: str, limit: Optional[int] = None):
        if not os.path.exists(file_path):
            raise FileNotFoundError(file_path)

        file_extension = os.path.splitext(file_path)[1]
        if file_extension != self.extension:
            raise ValueError(f"Wrong file handler, {self.__class__.__name__} does not suit for {file_extension} files")

        self.file_path = file_path
        self.limit = limit

    @abstractmethod
    def read(self) -> Iterable:
        """Read a list of dictionaries/str from a file."""
        pass


class FileWriter(ABC):
    extension = ''

    def __init__(self, file_path: str, overwrite: bool = False):
        if os.path.exists(file_path) and not overwrite:
            raise FileExistsError(file_path)

        file_extension = os.path.splitext(file_path)[1]
        if file_extension != self.extension:
            raise ValueError(f"Wrong file handler, {self.__class__.__name__} does not suit for {file_extension} files")

        self.file_path = file_path

    @abstractmethod
    def write(self, data: Iterator) -> None:
        """Write a list of dictionaries/str to a file."""
        pass
