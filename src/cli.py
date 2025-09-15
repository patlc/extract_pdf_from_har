# Copyright (c) 2025 COPYRIGHT
# SPDX-License-Identifier: MIT

import argparse
from har_file_parser import get_list_of_all_pdfs_in_har, get_pdf_requests, decode_and_sort_chunks, assemble_pdf, get_har_file_path

def main():
    parser = argparse.ArgumentParser(description='My CLI Application')
    
    # Define your commands here
    parser.add_argument('har_file', type=str, help='Path to the HAR file')
    
    # Add more arguments as needed
    args = parser.parse_args()


    har_file = args.har_file
    print(har_file)
    har_file_path = get_har_file_path(har_file)
    pdfs = get_list_of_all_pdfs_in_har(har_file_path)
    print(pdfs)
    for pdf in pdfs:
        pdf_requests = get_pdf_requests(har_file_path, pdf)
        sorted_chunks = decode_and_sort_chunks(pdf_requests)
        output_path = f"output_{pdf.split('/')[-1]}"
        assemble_pdf(sorted_chunks, output_path)
        print(f"Extracted PDF saved to: {output_path}")
    


if __name__ == '__main__':
    main()
import argparse
from har_file_parser import get_list_of_all_pdfs_in_har, get_pdf_requests, decode_and_sort_chunks, assemble_pdf, get_har_file_path

def main():
    parser = argparse.ArgumentParser(description='My CLI Application')
    
    # Define your commands here
    parser.add_argument('har_file', type=str, help='Path to the HAR file')
    
    # Add more arguments as needed
    args = parser.parse_args()


    har_file = args.har_file
    print(har_file)
    har_file_path = get_har_file_path(har_file)
    pdfs = get_list_of_all_pdfs_in_har(har_file_path)
    print(pdfs)
    for pdf in pdfs:
        pdf_requests = get_pdf_requests(har_file_path, pdf)
        sorted_chunks = decode_and_sort_chunks(pdf_requests)
        output_path = f"output_{pdf.split('/')[-1]}"
        assemble_pdf(sorted_chunks, output_path)
        print(f"Extracted PDF saved to: {output_path}")
    


if __name__ == '__main__':
    main()