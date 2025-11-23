#!/usr/bin/env python3
""" CLI entry point for Caesar Cypher script """

from typing import List

import click

from sources.caesar_cypher import caesar_encrypt, caesar_decrypt
from sources.cli_callbacks import shift_values_parser, remove_accents


def common_options(func):
    """ define common options for encrypt and decrypt subcommands """
    func = click.option(
        "-p", "--phrase",
        prompt="Phrase",
        callback=remove_accents,
        help="Phrase to encrypt/decrypt.",
    )(func)
    func = click.option(
        "-s", "--shift",
        prompt="Shift value(s) (integers)",
        callback=shift_values_parser,
        help="Shift value(s) (integers).",
    )(func)
    func = click.option(
        "-a", "--ascii",
        "use_ascii",
        is_flag=True,
        help="Use ASCII printable characters instead of alphabet.",
    )(func)
    return func


@click.group(help="A small Caesar cypher encoder/decoder CLI tool.")
def cli():
    """ sub commands group definition """
    pass  # pylint: disable=unnecessary-pass  # prevent empty function warning


@cli.command()
@common_options
def encrypt(phrase: str, shift: List[int], use_ascii: bool):
    """ Encrypt a phrase. """
    click.echo(caesar_encrypt(phrase, shift, use_ascii))


@cli.command()
@common_options
def decrypt(phrase: str, shift: List[int], use_ascii: bool):
    """ Decrypt a phrase. """
    click.echo(caesar_decrypt(phrase, shift, use_ascii))


if __name__ == "__main__":
    cli()
