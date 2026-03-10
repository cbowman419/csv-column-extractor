#!/usr/bin/env python3
"""
Script to extract the first column from a CSV file and export it to a new CSV file.
Usage: python3 extract_first_column.py <input_file> <output_file>
"""

import csv
import sys
import os

def extract_first_column(input_file, output_file):
    """
    Extract the first column from input CSV and write to output CSV.
    
    Args:
        input_file: Path to input CSV file
        output_file: Path to output CSV file
    """
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' not found.")
        sys.exit(1)
    
    try:
        with open(input_file, 'r', encoding='utf-8') as infile, \
             open(output_file, 'w', newline='', encoding='utf-8') as outfile:
            
            reader = csv.reader(infile)
            writer = csv.writer(outfile)
            
            row_count = 0
            for row in reader:
                if row:  # Check row isn't empty
                    writer.writerow([row[0]])
                    row_count += 1
            
            print(f"Success! Extracted {row_count} rows from first column.")
            print(f"Output saved to: {output_file}")
    
    except Exception as e:
        print(f"Error processing file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 extract_first_column.py <input_file> <output_file>")
        print("Example: python3 extract_first_column.py data.csv output.csv")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    extract_first_column(input_file, output_file)
