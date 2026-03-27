import os
import pytest
from typing import Iterator

from pb_utils.file_handlers import file_reader_factory
from pb_utils.file_handlers.aggregator import FileReaderAggregator
from pb_utils.file_handlers.csv_handler import CSVFileReader
from pb_utils.file_handlers.jsonl_handler import JSONLFileReader
from pb_utils.file_handlers.tsv_handler import TSVFileReader
from pb_utils.file_handlers.txt_handler import TXTFileReader


TESTS_DATA = os.path.join(os.path.dirname(__file__), 'data')

test_data_csv = os.path.join(TESTS_DATA, 'dummy_file.csv')
test_data_jsonl = os.path.join(TESTS_DATA, 'dummy_file.jsonl')
test_data_tsv = os.path.join(TESTS_DATA, 'dummy_file.tsv')
test_data_txt = os.path.join(TESTS_DATA, 'dummy_file.txt')


def test_file_reader_factory():
    reader = file_reader_factory(file_path=test_data_csv)
    assert isinstance(reader, CSVFileReader)
    reader = file_reader_factory(file_path=test_data_jsonl)
    assert isinstance(reader, JSONLFileReader)
    reader = file_reader_factory(file_path=test_data_tsv)
    assert isinstance(reader, TSVFileReader)
    reader = file_reader_factory(file_path=test_data_txt)
    assert isinstance(reader, TXTFileReader)
    reader = file_reader_factory(file_path=[test_data_csv, test_data_jsonl])
    assert isinstance(reader, FileReaderAggregator)
    with pytest.raises(ValueError):
        file_reader_factory(file_path='fake_path.abc')


@pytest.mark.parametrize("file_path, reader_class", [
    (test_data_csv, CSVFileReader),
    (test_data_jsonl, JSONLFileReader),
    (test_data_tsv, TSVFileReader),
    (test_data_txt, TXTFileReader),
])
def test_file_reader_dict(file_path, reader_class):
    reader = reader_class(file_path=file_path, limit=None)
    data_yielder = reader.read()
    assert isinstance(data_yielder, Iterator)
    list_of_items = list(data_yielder)
    assert len(list_of_items) == 10
    if isinstance(list_of_items[0], dict):
        assert list_of_items[0] == {'id': '1', 'name': 'Alice', 'email': 'alice@example.com'}
        assert list_of_items[-1] == {'id': '10', 'name': 'Judy', 'email': 'judy@example.com'}
    elif isinstance(list_of_items[0], str):
        assert list_of_items[0] == 'Alice'
        assert list_of_items[-1] == 'Judy'
    else:
        raise AssertionError(f"Unexpected format for item {list_of_items[0]}")


@pytest.mark.parametrize("file_path, reader_class", [
    (test_data_csv, CSVFileReader),
    (test_data_jsonl, JSONLFileReader),
    (test_data_tsv, TSVFileReader),
    (test_data_txt, TXTFileReader),
])
def test_file_reader_with_higher_limit(file_path, reader_class):
    reader = reader_class(file_path=file_path, limit=100)
    data_yielder = reader.read()
    assert isinstance(data_yielder, Iterator)
    list_of_items = list(data_yielder)
    assert len(list_of_items) == 10
    if isinstance(list_of_items[0], dict):
        assert list_of_items[0] == {'id': '1', 'name': 'Alice', 'email': 'alice@example.com'}
        assert list_of_items[-1] == {'id': '10', 'name': 'Judy', 'email': 'judy@example.com'}
    elif isinstance(list_of_items[0], str):
        assert list_of_items[0] == 'Alice'
        assert list_of_items[-1] == 'Judy'
    else:
        raise AssertionError(f"Unexpected format for item {list_of_items[0]}")


@pytest.mark.parametrize("file_path, reader_class", [
    (test_data_csv, CSVFileReader),
    (test_data_jsonl, JSONLFileReader),
    (test_data_tsv, TSVFileReader),
    (test_data_txt, TXTFileReader),
])
def test_file_reader_with_limit(file_path, reader_class):
    reader = reader_class(file_path=file_path, limit=5)
    data_yielder = reader.read()
    assert isinstance(data_yielder, Iterator)
    list_of_items = list(data_yielder)
    assert len(list_of_items) == 5
    if isinstance(list_of_items[0], dict):
        assert list_of_items[0] == {'id': '1', 'name': 'Alice', 'email': 'alice@example.com'}
        assert list_of_items[-1] == {'id': '5', 'name': 'Eve', 'email': 'eve@example.com'}
    elif isinstance(list_of_items[0], str):
        assert list_of_items[0] == 'Alice'
        assert list_of_items[-1] == 'Eve'
    else:
        raise AssertionError(f"Unexpected format for item {list_of_items[0]}")


@pytest.mark.parametrize("file_path, reader_class", [
    ('unknown_path.csv', CSVFileReader),
    ('unknown_path.jsonl', JSONLFileReader),
    ('unknown_path.tsv', TSVFileReader),
    ('unknown_path.txt', TXTFileReader),
])
def test_file_reader_with_inexistant_file_path(file_path, reader_class):
    with pytest.raises(FileNotFoundError):
        reader_class(file_path=file_path)


@pytest.mark.parametrize("file_path, reader_class", [
    (test_data_tsv, CSVFileReader),
    (test_data_csv, JSONLFileReader),
    (test_data_jsonl, TSVFileReader),
    (test_data_csv, TXTFileReader),
])
def test_file_reader_wrong_extension(file_path, reader_class):
    with pytest.raises(ValueError):
        reader_class(file_path=file_path)


def test_file_reader_aggregator():
    reader = FileReaderAggregator(file_readers=[
        CSVFileReader(file_path=test_data_csv),
        JSONLFileReader(file_path=test_data_jsonl),
    ])
    data_yielder = reader.read()
    assert isinstance(data_yielder, Iterator)
    list_of_items = list(data_yielder)
    assert len(list_of_items) == 20
    assert list_of_items[0] == {'id': '1', 'name': 'Alice', 'email': 'alice@example.com'}
    assert list_of_items[1] == {'id': '2', 'name': 'Bob', 'email': 'bob@example.com'}
    assert list_of_items[10] == {'id': '1', 'name': 'Alice', 'email': 'alice@example.com'}
    assert list_of_items[11] == {'id': '2', 'name': 'Bob', 'email': 'bob@example.com'}


def test_file_reader_aggregator_with_limit():
    reader = FileReaderAggregator(file_readers=[
        CSVFileReader(file_path=test_data_csv),
        JSONLFileReader(file_path=test_data_jsonl),
    ], limit=15)
    data_yielder = reader.read()
    assert isinstance(data_yielder, Iterator)
    list_of_items = list(data_yielder)
    assert len(list_of_items) == 15
    assert list_of_items[0] == {'id': '1', 'name': 'Alice', 'email': 'alice@example.com'}
    assert list_of_items[1] == {'id': '2', 'name': 'Bob', 'email': 'bob@example.com'}
    assert list_of_items[10] == {'id': '1', 'name': 'Alice', 'email': 'alice@example.com'}
    assert list_of_items[11] == {'id': '2', 'name': 'Bob', 'email': 'bob@example.com'}
