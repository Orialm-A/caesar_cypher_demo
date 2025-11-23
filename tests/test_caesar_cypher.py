""" Unit tests for cypher functions """

from sources.caesar_cypher import caesar_encrypt, caesar_decrypt


def test_letter_encryption_decryption():
    """ Unit test to ensure alphabet encryption and decryption works properly """
    text = "Hello, world!"
    shifts = [3]
    encrypted = caesar_encrypt(text, shifts, use_ascii=False)
    assert encrypted == "Khoor, zruog!"  # hand checked
    decrypted = caesar_decrypt(encrypted, shifts, use_ascii=False)
    assert decrypted == text


def test_ascii_encryption_decryption():
    """ Unit test to ensure ascii encryption and decryption works properly """

    text = "Hello, world!"
    shifts = [3]
    encrypted = caesar_encrypt(text, shifts, use_ascii=True)
    assert encrypted != text  # ensure encryption did something
    decrypted = caesar_decrypt(encrypted, shifts, use_ascii=True)
    assert decrypted == text


def test_multi_shifts_encryption():
    """ Unit test to ensure shifts from a list are used one after the other """
    text = "a a a"
    shifts = [1, 2, 3]
    encrypted = caesar_encrypt(text, shifts, use_ascii=False)
    assert encrypted == "b c d"
    decrypted = caesar_decrypt(encrypted, shifts, use_ascii=False)
    assert decrypted == text
