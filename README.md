# Extract PDF from HAR

A Python command-line tool for extracting PDF files from HTTP Archive (HAR) files.

## Description

This tool analyzes HAR files (HTTP Archive format) to locate and extract PDF files that were downloaded during web browsing sessions. It can process single HAR files, directories containing HAR files, or glob patterns to match multiple files.

## Features

- Extract PDF files from HAR archives
- Support for single files, directories, or glob patterns
- Automatic chunked PDF reassembly
- Command-line interface
- MIT licensed

## Installation

### Using uv (Recommended)

```bash
git clone <repository-url>
cd extract_pdf_from_har

# Install dependencies with uv
uv sync

# Run the tool
uv run python src/harPdfExtractor.py /path/to/file.har
```

### Using pip

```bash
git clone <repository-url>
cd extract_pdf_from_har
pip install -r requirements.txt
```

## Usage

### Basic Usage

Extract PDFs from a single HAR file:

```bash
# With uv
uv run python src/harPdfExtractor.py /path/to/file.har

# With pip
python src/harPdfExtractor.py /path/to/file.har
```

### Command Line Options

```bash
uv run python src/harPdfExtractor.py [-h] har_files

positional arguments:
  har_files   Path to the HAR file(s), directory, or glob pattern

optional arguments:
  -h, --help  show this help message and exit
```

### Examples

```bash
# Process a single HAR file
uv run python src/harPdfExtractor.py capture.har

# Process all HAR files in a directory
uv run python src/harPdfExtractor.py /path/to/har/files/

# Use a glob pattern
uv run python src/harPdfExtractor.py "*.har"

# Process multiple HAR files in current directory
uv run python src/harPdfExtractor.py "*.har"
```

## Output

The tool will:
1. Scan all provided HAR files for PDF content
2. Show processing progress for each file
3. Extract and save PDFs with the naming pattern: `output_<original_filename>.pdf`

Example output:
```
Processing 2 HAR file(s)...
Processing HAR file: /path/to/capture1.har
['https://example.com/document.pdf', 'https://site.com/report.pdf']
Processing PDF URL: https://example.com/document.pdf with 3 requests
Extracted PDF saved to: output_document.pdf
Processing PDF URL: https://site.com/report.pdf with 1 requests  
Extracted PDF saved to: output_report.pdf
Processing HAR file: /path/to/capture2.har
[]
Processing completed.
```

## How It Works

1. **HAR File Discovery**: Finds HAR files using the provided path/pattern
2. **HAR File Parsing**: Reads and validates HAR files (HTTP Archive format)
3. **PDF Detection**: Scans HTTP requests/responses for PDF content
4. **Chunk Assembly**: Reconstructs PDFs from potentially chunked HTTP responses
5. **File Output**: Saves extracted PDFs to the current directory

## Requirements

- Python 3.8+
- Dependencies managed via `pyproject.toml`

## Development

### Using uv for Development

```bash
# Clone and setup
git clone <repository-url>
cd extract_pdf_from_har

# Install development dependencies
uv sync --dev

# Run tests (if available)
uv run pytest

# Run the tool in development
uv run python src/harPdfExtractor.py test.har
```

## File Structure

```
extract_pdf_from_har/
├── src/
│   ├── __init__.py
│   ├── harPdfExtractor.py  # Main command-line interface
│   └── har_file_parser.py  # HAR file processing logic
├── tests/                  # Test files (if any)
├── README.md
└── LICENSE
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Let's not do that okay?

## License

This project is licensed under the MIT License. See the LICENSE file for more details.