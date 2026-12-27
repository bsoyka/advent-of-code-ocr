# Advent of Code OCR

**Advent of Code OCR** is a Python library that converts Advent of Code ASCII art
letters to plain characters.

Put simply, it converts something like this to plain text:

```text
 ██  ███   ██
█  █ █  █ █  █
█  █ ███  █
████ █  █ █
█  █ █  █ █  █
█  █ ███   ██
```

[![Total Downloads](https://img.shields.io/pepy/dt/advent-of-code-ocr)][pypi]
[![Supported Versions](https://img.shields.io/pypi/pyversions/advent-of-code-ocr.svg)][pypi]
[![Testing Status](https://img.shields.io/github/actions/workflow/status/bsoyka/advent-of-code-ocr/test.yml?branch=main&label=tests)][testing]
[![Coverage](https://img.shields.io/codecov/c/github/bsoyka/advent-of-code-ocr)][codecov]
[![GitHub last commit](https://img.shields.io/github/last-commit/bsoyka/advent-of-code-ocr)][github]

## Installation and usage

Advent of Code OCR is [available on PyPI][pypi].
Install it with your preferred package manager:

```sh
$ uv add advent-of-code-ocr
$ pip install advent-of-code-ocr
```

The library has no runtime dependencies. To use the command-line interface,
install the `cli` extra, which includes Click.

```sh
$ uv add 'advent-of-code-ocr[cli]'
$ pip install 'advent-of-code-ocr[cli]'
$ python -m advent_of_code_ocr --help
```

Advent of Code OCR officially supports Python 3.9+.

**[Read the documentation][docs]** to learn how to use Advent of Code OCR.

---

Advent of Code is a registered trademark of Eric K Wastl in the United States. This
project is not affiliated with nor endorsed by Advent of Code.

[codecov]: https://codecov.io/github/bsoyka/advent-of-code-ocr

[docs]: https://aoc-ocr.bsoyka.me/

[github]: https://github.com/bsoyka/advent-of-code-ocr

[license]: https://github.com/bsoyka/advent-of-code-ocr/blob/master/LICENSE

[pypi]: https://pypi.org/project/advent-of-code-ocr/

[testing]: https://github.com/bsoyka/advent-of-code-ocr/actions/workflows/test.yml
