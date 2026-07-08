from strategies import EncryptionStrategy, CompressionStrategy
from data_processor import DataProcessor

if __name__ == "__main__":  # pragma: no cover
    data_stream = [78, 82, 91, 65, 40, 99, 88]

    processor = DataProcessor(EncryptionStrategy())
    print(processor.execute(data_stream))

    processor = DataProcessor(CompressionStrategy())
    print(processor.execute(data_stream))