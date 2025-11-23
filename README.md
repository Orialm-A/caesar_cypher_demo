# Caesar Cipher CLI Tool

A lightweight Python command-line tool implementing an extended Caesar cipher. It supports both classic alphabet shifting and full printable ASCII shifting, multiple cyclic shifts (Vigenère-style), accent stripping, and a clean Click-based command-line interface.
The project serves as a coding-style example and includes a full pytest test suite.

---

## Features

### Alphabet mode  
Shifts only letters (A–Z, a–z). Non-letters stay unchanged.

### ASCII mode (`--ascii`)  
Shifts **all printable ASCII** characters, from `32` (space) to `126` (`~`).

### Multiple shifts  
Example:

Using `-s "12 4 13"` applies cyclic shifts: +12 to the first letter, +4 to the second letter, +13 to the third letter, +12 again to the fourth letter…

This is equivalent to a generalized **Vigenère cipher**.

### Accent normalization  
Accented characters such as "É", "à" "ë" are automatically normalized ("Élève à Noël" --> "Eleve a Noel"). This guarantees full compatibility with ASCII shifting.

----

## Usage

```sh
pip install -r requirements.txt
# Encrypt with alphabetical mode
python main.py encrypt -p "Hello, world!" -s 3
# --> "Khoor, Zruog!"

# Decrypt with ascii mode and several shift values. The script automatically handles the `-s` input, whatever non digit characters are used
python3 main.py decrypt -p 'hzp-%0@-s3"hA' -s "32, 21 4" --ascii
# --> "Hello, world!""

PYTHONPATH=. pytest -q
# .....                                                                               [100%]
# 5 passed in 0.02s


```



