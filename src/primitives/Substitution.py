class FileSubstitution:
    def __init__(self, input_file, output_file, substitution_table):
        self.input_file = input_file
        self.output_file = output_file
        self.substitution_table = substitution_table

    def substitute_bytes(self, input_bytes):
        substituted_bytes = bytes([self.substitution_table.get(byte, byte) for byte in input_bytes])
        return substituted_bytes

    def substitute(self):
        with open(self.input_file, 'rb') as f:
            input_data = f.read()

        substituted_data = self.substitute_bytes(input_data)

        with open(self.output_file, 'wb') as f:
            f.write(substituted_data)
