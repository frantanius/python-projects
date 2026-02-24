"""
JPG to PNG Converter Script

Description:
This script converts all image files inside a source folder
into PNG format and saves them into a target output folder.

How to Run:
-----------
python JPGtoPNGconverter.py <source_folder> <output_folder>

Example:
--------
python JPGtoPNGconverter.py images/ new/

Arguments:
----------
1. source_folder  -> Folder containing the images to convert
2. output_folder  -> Folder where converted PNG images will be saved

Notes:
------
- Make sure the source folder exists.
- The output folder will be created automatically if it does not exist.
- Ensure Pillow is installed before running the script:
  pip install pillow
"""

import sys
import os
from PIL import Image

# Get command-line arguments
source = sys.argv[1]
output = sys.argv[2]

# Create output directory if it does not exist
if not os.path.exists(output):
    os.makedirs(output)

# Loop through all files in the source folder
for filename in os.listdir(source):
    img = Image.open(f'{source}{filename}')
    img_name = os.path.splitext(filename)[0]
    img.save(f'{output}{img_name}.png', 'png')

    print(f"{filename} converted successfully!")
