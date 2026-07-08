class EncryptionStrategy:
    def process(self, data):
        key = 0x4F
        return [x ^ key for x in data]


class CompressionStrategy:
    def process(self, data):
        factor = 0.85
        return [round(x * factor, 2) for x in data]