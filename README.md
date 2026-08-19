# Any File to Markdown

Convert almost any file (PDF, DOCX, XLSX, PPTX, HTML, CSV, JSON, TXT, MD, MP3, WAV, JPG, PNG, ZIP, MSG, IPYNB, RSS, Atom, and more) to Markdown using [Microsoft MarkItDown](https://github.com/microsoft/markitdown).

## Setup

Requires Python 3.10+.

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python convert_pdf.py <input_file> [output_file]
```

- If `output_file` is omitted, the output is saved next to the input with a `.md` extension.

### Examples

```bash
python convert_pdf.py document.pdf
python convert_pdf.py audio.mp3
python convert_pdf.py report.docx output.md
python convert_pdf.py notes.txt notes_converted.md
```

Audio files (MP3, WAV) are transcribed to text via speech recognition; images are described using the configured LLM backend.

## Using as a function

```python
from convert_pdf import convert_to_markdown

success = convert_to_markdown("document.pdf")
# success = convert_to_markdown("audio.mp3", "transcript.md")
```

## Exit codes

- `0` – conversion succeeded
- `1` – missing arguments, unsupported format, or conversion error
