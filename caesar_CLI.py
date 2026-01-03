#!/usr/bin/env python

from lib.caesar import caesar
import click
from click import command, option, group

@group()
def cli():
    """Caesar Cipher Command Line Interface"""
    pass

@command()
@option('--text', '-t', required=True, help='Text to encrypt or decrypt')
@option('--shift', '-s', default=3, help='Shift value for decryption', type=int)
@option('--salt', '-a', default=None, help='Salt value for decryption')
def caesar_encrypt(text, shift, salt):
    caesar_instance = caesar()
    encrypted_text = caesar_instance.caesar_encrypt(text, shift=shift, salt=salt)
    click.echo(f"Encrypted: {encrypted_text}")


@command()
@option('--text', '-t', required=True, help='Text to encrypt or decrypt')
@option('--shift', '-s', default=3, help='Shift value for decryption', type=int)
@option('--salt', '-a', default=None, help='Salt value for decryption')
def caesar_decrypt(text, shift, salt):
    """
    # provide n example on how to use the cli
    ./caesar_CLI.py decrypt --text "Khoor Zruog"

    Docstring for decrypt
    
    :param text: Description
    """
    
    caesar_instance = caesar()
    decrypted_text = caesar_instance.caesar_decrypt(text, shift=shift, salt=salt)
    click.echo(f"Decrypted: {decrypted_text}")

cli.add_command(caesar_encrypt)
cli.add_command(caesar_decrypt)

if __name__ == "__main__":
    cli()