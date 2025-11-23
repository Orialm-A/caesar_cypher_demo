""" Unit tests for CLI callback functions """

from sources.cli_callbacks import shift_values_parser, remove_accents


def test_shift_values_parser():
    """ Unit test to ensure numbers are correctly extracted from `--shift` into a list """
    value = shift_values_parser(None, None, "12 3a 45é67..89")
    assert value == [12, 3, 45, 67, 89]


def test_remove_accents():
    """ Unit test to ensure accents are correctly removed from `--phrase` """
    assert remove_accents(None, None, "élève à Noël") == "eleve a Noel"
