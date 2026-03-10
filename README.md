# CSV First Column Extractor

A simple Python script to extract the first column from a CSV file and export it to a new CSV file.

## Requirements

- Python 3.x (tested with Python 3.14.3)
- No external dependencies required

## Usage

```bash
python3 extract_first_column.py <input_file> <output_file>
```

## Example

```bash
python3 extract_first_column.py data.csv output.csv
```

## Features

- Extracts first column from any CSV file
- Handles empty rows gracefully
- UTF-8 encoding support
- Error handling for missing files
- Progress feedback

## Testing

Create a sample CSV file to test:

```bash
echo -e "Name,Age,City\nJohn,30,NYC\nJane,25,LA\nBob,35,Chicago" > test_data.csv
python3 extract_first_column.py test_data.csv output.csv
cat output.csv
```
