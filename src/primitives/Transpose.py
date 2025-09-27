class FileTranspose:
    def __init__(self, input_file, output_file, transpose_amount):
        self.input_file = input_file
        self.output_file = output_file
        self.transpose_amount = transpose_amount

    def transpose_bytes(self, input_bytes):
        transposed_bytes = bytes([input_bytes[(i + self.transpose_amount) % len(input_bytes)] for i in range(len(input_bytes))])
        return transposed_bytes

    def transpose(self):
        with open(self.input_file, 'rb') as f:
            input_data = f.read()

        transposed_data = self.transpose_bytes(input_data)

        with open(self.output_file, 'wb') as f:
            f.write(transposed_data)

