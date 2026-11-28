# mailmerge-lite

Offline CSV-to-document mail merge that fills templates into previewable, individually named text files.

## Features
- Uses familiar {{column}} placeholders in plain-text templates.
- Validates missing CSV columns before producing output.
- Dry-run preview is the default; --write is required to create files.
- Sanitizes output filenames and keeps every document local.

## Usage
```bash
python3 main.py people.csv letter.txt --name-field name --write
```

Python 3.10+ and the standard library are enough.

## Verify
```bash
python3 main.py --self-test
```

The self-test uses local sample data. The application does not send files or contact external services.

## Layout
- main.py — application and self-test.
- assets/flow.svg — animated project mark.
- LICENSE — MIT.

## License
MIT. See [LICENSE](LICENSE).
