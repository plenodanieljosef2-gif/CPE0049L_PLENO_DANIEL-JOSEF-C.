from src.calculator import add
from src.data_processor import DataProcessor
from src.strategies import EncryptionStrategy, CompressionStrategy


def test_add():
    assert add(2, 2) == 4


def test_encryption_strategy():
    data = [78, 82, 91]
    strategy = EncryptionStrategy()
    result = strategy.process(data)

    assert result == [1, 29, 20]


def test_compression_strategy():
    data = [100]
    strategy = CompressionStrategy()
    result = strategy.process(data)

    assert result == [85.0]


def test_data_processor():
    processor = DataProcessor(CompressionStrategy())
    result = processor.execute([100])

    assert result == [85.0]