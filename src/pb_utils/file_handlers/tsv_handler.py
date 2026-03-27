from pb_utils.file_handlers.csv_handler import CSVFileReader, CSVFileWriter


class TSVFileReader(CSVFileReader):
    extension = '.tsv'
    delimiter = '\t'


class TSVFileWriter(CSVFileWriter):
    extension = '.tsv'
    delimiter = '\t'
