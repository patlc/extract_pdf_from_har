import json
import base64
import re
from pathlib import Path
import glob
from typing import List


def collect_har_files(path_or_glob, validate: bool = True) -> List[Path]:
    """
    Given a single file path, a directory, or a glob pattern, return a sorted list
    of pathlib.Path objects for all matching .har files.

    If validate is True (default) each file is opened and parsed as JSON and only
    files that successfully parse and look like a HAR (top-level dict with
    log.entries) are returned.
    """
    p = Path(path_or_glob)
    candidates = []

    if p.exists():
        if p.is_file():
            candidates = [p]
        elif p.is_dir():
            candidates = [f for f in p.rglob("*") if f.is_file() and f.suffix.lower() == ".har"]
    else:
        matches = [Path(m) for m in glob.glob(str(path_or_glob), recursive=True)]
        candidates = [m for m in matches if m.is_file() and m.suffix.lower() == ".har"]

    result: List[Path] = []
    for f in sorted(candidates):
        if not f.suffix.endswith(".har"):
            continue
        if not validate:
            result.append(f)
            continue
        try:
            with f.open("r", encoding="utf-8") as fh:
                data = json.load(fh)
            if isinstance(data, dict) and "log" in data and isinstance(data["log"], dict) and "entries" in data["log"]:
                result.append(f)
        except Exception:
            # skip files that aren't valid JSON HARs
            continue
    print(f"Found {len(result)} valid HAR file(s) matching '{path_or_glob}'")
    return result


def get_har_file_path(har_file) -> object:
    path = Path(har_file)
    if not path.is_file():
        raise FileNotFoundError(f"The specified HAR file does not exist: {har_file}")
    print(path)
    return path


def get_pdf_requests(har_file_path, pdf_url):
    """Parses a HAR file and returns the list of requests for the specified PDF URL."""
    requests = []
    with open(har_file_path, 'r', encoding='utf-8') as f:
        har_data = json.load(f)
        for entry in har_data['log']['entries']:
            print(entry['request']['url'])
            # Find all entries with the matching PDF URL
            if entry['request']['url'].startswith(pdf_url):
                # Check for the Range header to identify chunked requests
                range_header = next((h for h in entry['request']['headers'] if h['name'].lower() == 'range'), None)
                if range_header:
                    requests.append(entry)
    print(f"Found {len(requests)} requests for PDF URL '{pdf_url}' in HAR file '{har_file_path}'")
    return requests

def extract_byte_range(range_string):
    """Extracts the start and end byte positions from a Range header value."""
    parts = range_string.split('=')
    if len(parts) != 2 or parts[0] != 'bytes':
        return None
    byte_range = parts[1].split('-')
    if len(byte_range) != 2:
        return None
    try:
        start = int(byte_range[0])
        end = int(byte_range[1])
        return start, end
    except ValueError:
        return None

# def parse_byte_range(range_string):
#     """Extracts the start and end byte positions from a Range header value."""
#     match = re.search(r'bytes=(\d+)-(\d+)', range_string)
#     if match:
#         return int(match.group(1)), int(match.group(2))
#     return None

def decode_and_sort_chunks(requests):
    """Decodes the content of each chunk and returns them sorted by byte range."""
    chunks = []
    for entry in requests:
        # Extract range from the request header
        range_header_value = next(h['value'] for h in entry['request']['headers'] if h['name'].lower() == 'range')
        start, end = extract_byte_range(range_header_value)
        
        # Decode the Base64 content
        encoded_content = entry['response']['content']['text']
        decoded_content = base64.b64decode(encoded_content)
        
        chunks.append({'start': start, 'end': end, 'data': decoded_content})
    
    # Sort chunks by their start byte
    chunks.sort(key=lambda x: x['start'])
    return chunks


def assemble_pdf(chunks, output_path):
    """Assembles the PDF file from the sorted chunks."""
    with open(output_path, 'wb') as f:
        for chunk in chunks:
            f.write(chunk['data'])



def get_list_of_all_pdfs_in_har(har_file_path) -> list:
    pdfs = []
    with open(har_file_path, 'r', encoding='utf-8') as f:
        har_data = json.load(f)
        for entry in har_data['log']['entries']:
            print(entry['request']['url'])
            # Find all entries with the matching PDF URL
            range_header = next((h for h in entry['request']['headers'] if h['name'].lower() == 'range'), None)
            if range_header is not None:
                if entry['request']['url'].count('.pdf') > 0:
                    if entry['request']['url'] not in pdfs:
                        pdfs.append(entry['request']['url'])
    return pdfs


def get_pdf_files_from_har(har_file_path, pdf_url, output_path):
    """Full process to extract and assemble PDF from HAR file."""
    pdf_requests = get_pdf_requests(har_file_path, pdf_url)
    sorted_chunks = decode_and_sort_chunks(pdf_requests)
    assemble_pdf(sorted_chunks, output_path)
    print(f"PDF successfully reconstructed as '{output_path}'")