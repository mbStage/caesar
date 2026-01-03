
class caesar:

    def __init__(self):

        self.letter_to_number = {
            'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6, 'H': 7,
            'I': 8, 'J': 9, 'K': 10, 'L': 11, 'M': 12, 'N': 13, 'O': 14,
            'P': 15, 'Q': 16, 'R': 17, 'S': 18, 'T': 19, 'U': 20, 'V': 21,
            'W': 22, 'X': 23, 'Y': 24, 'Z': 25
        }

        self.number_to_letter = {v: k for k, v in self.letter_to_number.items()}

    def caesar_encrypt(self, plaintext, shift, salt=None):
        ciphertext = ""
        if salt is None:
            salt = "A"
        len_salt = len(salt) - 1 if salt else 0
        salt_itter = 0
        for char in plaintext:
            if char.upper() in self.letter_to_number:
                is_lower = char.islower()
                base_char = char.upper()
                shifted_number = (self.letter_to_number[base_char] + shift + self.letter_to_number[salt[salt_itter].upper()]) % 26
                shifted_char = self.number_to_letter[shifted_number]
                if is_lower:
                    shifted_char = shifted_char.lower()
                ciphertext += shifted_char
            else:
                ciphertext += char
            salt_itter = (salt_itter + 1) % (len_salt + 1)
        return ciphertext

    def caesar_decrypt(self, ciphertext, shift, salt=None):
        plaintext = ""
        if salt is None:
            salt = "A"
        len_salt = len(salt) - 1 if salt else 0
        salt_itter = 0
        for char in ciphertext:
            if char.upper() in self.letter_to_number:
                is_lower = char.islower()
                base_char = char.upper()
                shifted_number = (self.letter_to_number[base_char] - shift - self.letter_to_number[salt[salt_itter].upper()]) % 26
                shifted_char = self.number_to_letter[shifted_number]
                if is_lower:
                    shifted_char = shifted_char.lower()
                plaintext += shifted_char
            else:
                plaintext += char
            salt_itter = (salt_itter + 1) % (len_salt + 1)
        return plaintext    

if __name__ == "__main__":
    sample_text = "Hello World"
    shift_value = 4
    salt = "KEY"

    caesar = caesar()
    encrypted = caesar.encrypt(sample_text, shift_value, salt=salt)
    print(f"Encrypted: {encrypted}")

    decrypted = caesar.decrypt(encrypted, shift_value, salt=salt)
    print(f"Decrypted: {decrypted}")