""" Caesar's cypher functions """

from itertools import cycle
from typing import List

__all__ = ["caesar_encrypt", "caesar_decrypt"]

PRINTABLE_BASE = 32  # (33 to exclude space)
PRINTABLE_END = 126
PRINTABLE_SIZE = PRINTABLE_END - PRINTABLE_BASE + 1


def _shift_letter(letter: str, shift: int) -> str:
    """
    Shift a single letter if it's in the alphabet, preserving the case
    Input:
        - letter: The letter to shift
        - shift: The offset to use
    Output:
        - The shifted letter
    """
    base = ord('A') if letter.isupper() else ord('a')
    shifted = chr(base + ((ord(letter) - base + shift) % 26))
    return shifted


def _shift_ascii(character: str, shift: int) -> str:
    """
    Shift a single character in the printable ASCII table
    Input:
        - character: The character to shift
        - shift: The offset to use
    Output:
        - The shifted character
    """
    character_code = ord(character)

    if PRINTABLE_BASE <= character_code <= PRINTABLE_END:
        shifted = chr(
            PRINTABLE_BASE + ((character_code - PRINTABLE_BASE + shift) % PRINTABLE_SIZE)
        )
        return shifted

    raise ValueError(f"Got an unexpected character: {character}")


def caesar_encrypt(phrase: str, shift_values: List[int], use_ascii: bool = False) -> str:
    """
    Encrypt a phrase using Caesar cypher.
    In:
        - phrase: The phrase to encrypt
        - shift_values: The offset to use for shift
        - use_ascii: Enable the shifts in the ASCII
    out:
        - Encrypted phrase
    """
    shift_cycle = cycle(shift_values)
    result = ""
    if use_ascii is True:
        result = "".join(
            _shift_ascii(character, next(shift_cycle)) for character in phrase
        )

    else:
        result = "".join(
            _shift_letter(character, next(shift_cycle)) if character.isalpha() else character for character in phrase
        )
    return result


def caesar_decrypt(phrase: str, shift_values: List[int], use_ascii: bool = False) -> str:
    """
    Decrypt a phrase using Caesar cypher.
    In:
        - phrase: The phrase to decrypt
        - shift_values: The offset to use for shift
        - use_ascii: Enable the shifts in the ASCII
    out:
        - Decrypted phrase
    """
    shift_values = [-value for value in shift_values]
    return caesar_encrypt(phrase, shift_values, use_ascii)
