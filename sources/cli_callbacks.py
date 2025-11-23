""" Callbacks for the CLI arguments """

import unicodedata
from typing import List

import click


__all__ = ["shift_values_parser", "remove_accents"]


# pylint: disable-next=unused-argument  # Click mandatory arguments
def shift_values_parser(ctx: click.core.Context, param: click.core.Option, shift_string: str) -> List[int]:
    """
    Parse the input to extract numbers and use them as shift values
    Input:
        - ctx: Click execution context (unused)
        - param: Click parameter being processed (unused)
        - shift_string: The string typed by the user for shift values
    Output:
        - List of shift values
    """
    shift_values = []
    current = ""

    for character in shift_string:
        if character.isdigit():
            current += character
        else:
            if current:
                shift_values.append(int(current))
                current = ""

    if current:
        shift_values.append(int(current))

    return shift_values


# pylint: disable-next=unused-argument  # Click mandatory arguments
def remove_accents(ctx: click.core.Context, param: click.core.Option, text: str) -> str:
    """
    Normalize accents (é → e, à → a, ç → c, etc.)
    Input:
        - ctx: Click execution context (unused)
        - param: Click parameter being processed (unused)
        - text: The text to normalize
    Output:
        - Normalized text
    """
    normalized = unicodedata.normalize("NFD", text)
    return "".join(c for c in normalized if unicodedata.category(c) != "Mn")
