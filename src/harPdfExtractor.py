
import argparse
from har_file_parser import get_list_of_all_pdfs_in_har, get_pdf_requests
from har_file_parser import decode_and_sort_chunks, assemble_pdf, collect_har_files

def process_har_file(har_file_path):
    pdfs = get_list_of_all_pdfs_in_har(har_file_path)
    print(pdfs)
    for pdf in pdfs:
        pdf_requests = get_pdf_requests(har_file_path, pdf)
        print(f"Processing PDF URL: {pdf} with {len(pdf_requests)} requests")
        sorted_chunks = decode_and_sort_chunks(pdf_requests)
        output_path = f"output_{pdf.split('/')[-1]}"
        assemble_pdf(sorted_chunks, output_path)
        print(f"Extracted PDF saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(description='My CLI Application')
    
  
    parser.add_argument('har_files', type=str, help='Path to the HAR file(s).')
    args = parser.parse_args()


    har_files = args.har_files
    har_files_list = collect_har_files(har_files)
    print(f"Processing {len(har_files_list)} HAR file(s)...")
    for har_file_path in har_files_list:
        print(f"Processing HAR file: {har_file_path}")
        process_har_file(har_file_path)
    print("Processing completed.")
    


if __name__ == '__main__':
    main()