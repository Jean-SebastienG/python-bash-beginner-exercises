import fileinput
import sys
from pathlib import Path

# Process multiple files line by line (like bash: for file in *.txt; do...)
with fileinput.input(files=['file1.txt', 'file2.txt'], mode='r') as f:
    for line in f:
        line_num = fileinput.filelineno()  # Line number in current file
        file_name = fileinput.filename()   # Current file name
        print(f"{file_name}:{line_num}: {line.strip()}")

# In-place editing (like sed -i in bash)
with fileinput.input(files=['config.txt'], inplace=True) as f:
    for line in f:
        # Replace old values with new ones
        modified_line = line.replace('DEBUG=True', 'DEBUG=False')
        sys.stdout.write(modified_line)  # Write back to file
