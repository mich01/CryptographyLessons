class FileXOR:
    def __init__(self, input_file, output_file, xor_key):
        self.input_file = input_file
        self.output_file = output_file
        self.xor_key = xor_key

    def xor_bytes(self, input_bytes):
        key_length = len(self.xor_key)
        return bytes([input_bytes[i] ^ self.xor_key[i % key_length] for i in range(len(input_bytes))])

    def encrypt(self):
        with open(self.input_file, 'rb') as f:
            input_data = f.read()

        encrypted_data = self.xor_bytes(input_data)

        with open(self.output_file, 'wb') as f:
            f.write(encrypted_data)

    def decrypt(self):
        with open(self.input_file, 'rb') as f:
            encrypted_data = f.read()

        decrypted_data = self.xor_bytes(encrypted_data)

        with open(self.output_file, 'wb') as f:
            f.write(decrypted_data)


