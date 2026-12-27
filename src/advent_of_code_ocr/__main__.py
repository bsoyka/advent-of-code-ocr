"""Main entry point for the Advent of Code OCR package."""

if __name__ == '__main__':
    try:
        from advent_of_code_ocr.cli import convert
    except ModuleNotFoundError as exc:
        if exc.name != 'click':
            raise
        message = "Install 'advent-of-code-ocr[cli]' to use the CLI."
        raise SystemExit(message) from None

    convert()
