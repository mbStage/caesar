from lib.caesar import caesar

def test_decrypt_no_salt():
    caesar_instance = caesar()
    ciphertext = "Khoor Zruog"
    plaintext = caesar_instance.caesar_decrypt(ciphertext, shift=3, salt=None)
    assert plaintext == "Hello World"

def test_caesar_decrypt_with_salt():
    caesar_instance = caesar()
    ciphertext = "Vmnzw Kwtzl"
    plaintext = caesar_instance.caesar_decrypt(ciphertext, shift=4, salt="KEY")
    assert plaintext == "Hello World"

def test_caesar_encrypt_no_salt():
    caesar_instance = caesar()
    plaintext = "Hello World"
    ciphertext = caesar_instance.caesar_encrypt(plaintext, shift=3, salt=None)
    assert ciphertext == "Khoor Zruog"  

def test_caesar_encrypt_with_salt():
    caesar_instance = caesar()
    plaintext = "Hello World"
    ciphertext = caesar_instance.caesar_encrypt(plaintext, shift=4, salt="KEY")
    assert ciphertext == "Vmnzw Kwtzl"