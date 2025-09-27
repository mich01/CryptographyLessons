class FileBitwiseNOT:
    def __init__(self, input_file, output_file):
        self.input_file = input_file
        self.output_file = output_file

    def bitwise_not_bytes(self, input_bytes):
        not_bytes = bytes([~byte & 0xFF for byte in input_bytes])
        return not_bytes

    def perform_bitwise_not(self):
        with open(self.input_file, 'rb') as f:
            input_data = f.read()

        not_data = self.bitwise_not_bytes(input_data)

        with open(self.output_file, 'wb') as f:
            f.write(not_data)
