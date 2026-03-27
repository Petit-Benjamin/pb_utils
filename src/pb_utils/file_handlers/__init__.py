import os
from typing import Literal, get_args

from pb_utils.file_handlers.base import FileReader, FileWriter
from pb_utils.file_handlers.aggregator import FileReaderAggregator

FileHandlerKind = Literal['csv', 'tsv', 'jsonl', 'txt']


def file_reader_factory(file_path: str | list[str], **kwargs) -> FileReader:

    if isinstance(file_path, list):
        return FileReaderAggregator(file_readers=[file_reader_factory(file_path=file) for file in file_path], **kwargs)

    extension = os.path.splitext(file_path)[1]
    extension = extension[1:]  # remove the dot
    match extension:
        case 'csv':
            from pb_utils.file_handlers.csv_handler import CSVFileReader
            file_reader = CSVFileReader(file_path=file_path, **kwargs)
        case 'tsv':
            from pb_utils.file_handlers.tsv_handler import TSVFileReader
            file_reader = TSVFileReader(file_path=file_path, **kwargs)
        case 'jsonl':
            from pb_utils.file_handlers.jsonl_handler import JSONLFileReader
            file_reader = JSONLFileReader(file_path=file_path, **kwargs)
        case 'txt':
            from pb_utils.file_handlers.txt_handler import TXTFileReader
            file_reader = TXTFileReader(file_path=file_path, **kwargs)
        case _:
            raise ValueError(f"No reader for '{extension}'. There are the available readers: {get_args(FileHandlerKind)}")
    return file_reader


def file_writer_factory(file_path: str, **kwargs) -> FileWriter:
    extension = os.path.splitext(file_path)[1]
    extension = extension[1:]  # remove the dot
    match extension:
        case 'csv':
            from pb_utils.file_handlers.csv_handler import CSVFileWriter
            file_writer = CSVFileWriter(file_path=file_path, **kwargs)
        case 'tsv':
            from pb_utils.file_handlers.tsv_handler import TSVFileWriter
            file_writer = TSVFileWriter(file_path=file_path, **kwargs)
        case 'jsonl':
            from pb_utils.file_handlers.jsonl_handler import JSONLFileWriter
            file_writer = JSONLFileWriter(file_path=file_path, **kwargs)
        case 'txt':
            from pb_utils.file_handlers.txt_handler import TXTFileWriter
            file_writer = TXTFileWriter(file_path=file_path, **kwargs)
        case _:
            raise ValueError(f"No writer for '{extension}'. There are the available writers: {get_args(FileHandlerKind)}")
    return file_writer
