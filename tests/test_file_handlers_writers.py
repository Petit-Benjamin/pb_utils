import os
import shutil
import pytest

from pb_utils.file_handlers import file_writer_factory
from pb_utils.file_handlers.csv_handler import CSVFileWriter
from pb_utils.file_handlers.jsonl_handler import JSONLFileWriter
from pb_utils.file_handlers.tsv_handler import TSVFileWriter
from pb_utils.file_handlers.txt_handler import TXTFileWriter


TESTS_DATA = os.path.join(os.path.dirname(__file__), 'data')
TEMP_TESTS_DATA = os.path.join(TESTS_DATA, 'temp')

test_data_csv = os.path.join(TEMP_TESTS_DATA, 'temp.csv')
test_data_jsonl = os.path.join(TEMP_TESTS_DATA, 'temp.jsonl')
test_data_tsv = os.path.join(TEMP_TESTS_DATA, 'temp.tsv')
test_data_txt = os.path.join(TEMP_TESTS_DATA, 'temp.txt')

@pytest.fixture(scope="module", autouse=True)
def setup_and_teardown_folder():
    # Setup: Create folder
    if not os.path.exists(TEMP_TESTS_DATA):
        os.makedirs(TEMP_TESTS_DATA)
    yield  # This pauses here until all tests are done

    # Teardown: Delete folder
    if os.path.exists(TEMP_TESTS_DATA):
        shutil.rmtree(TEMP_TESTS_DATA)

data = [{"key1": "value1", "key2": "value2"}, {"key1": "value3", "key2": "value4"}]


def test_file_writer_factory():
    reader = file_writer_factory(file_path=test_data_csv)
    assert isinstance(reader, CSVFileWriter)
    reader = file_writer_factory(file_path=test_data_jsonl)
    assert isinstance(reader, JSONLFileWriter)
    reader = file_writer_factory(file_path=test_data_tsv)
    assert isinstance(reader, TSVFileWriter)
    reader = file_writer_factory(file_path=test_data_txt)
    assert isinstance(reader, TXTFileWriter)
    with pytest.raises(ValueError):
        file_writer_factory(file_path='fake_path.abc')

def test_csv_file_writer():
    writer = CSVFileWriter(test_data_csv)
    writer.write(iter(data))
    with open(test_data_csv, 'r') as f:
        content = f.read()
    assert content == "key1,key2\nvalue1,value2\nvalue3,value4\n"

    with pytest.raises(FileExistsError):
        CSVFileWriter(test_data_csv, overwrite=False)
    CSVFileWriter(test_data_csv, overwrite=True)

def test_jsonl_file_writer():
    writer = JSONLFileWriter(test_data_jsonl)
    writer.write(iter(data))
    with open(test_data_jsonl, 'r') as f:
        content = f.readlines()
    assert content == ['{"key1": "value1", "key2": "value2"}\n', '{"key1": "value3", "key2": "value4"}\n']

    with pytest.raises(FileExistsError):
        JSONLFileWriter(test_data_jsonl, overwrite=False)
    JSONLFileWriter(test_data_jsonl, overwrite=True)

def test_tsv_file_writer():
    writer = TSVFileWriter(test_data_tsv)
    writer.write(iter(data))
    with open(test_data_tsv, 'r') as f:
        content = f.read()
    assert content == "key1\tkey2\nvalue1\tvalue2\nvalue3\tvalue4\n"

    with pytest.raises(FileExistsError):
        TSVFileWriter(test_data_tsv, overwrite=False)
    TSVFileWriter(test_data_tsv, overwrite=True)


def test_txt_file_writer():
    writer = TXTFileWriter(test_data_txt)
    writer.write(iter(['Alice', 'Bob']))
    with open(test_data_txt, 'r') as f:
        content = f.read()
    assert content == "Alice\nBob\n"

    with pytest.raises(FileExistsError):
        TXTFileWriter(test_data_txt, overwrite=False)
    TXTFileWriter(test_data_txt, overwrite=True)
