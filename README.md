# AOI After Wave – Solder Defect Detection

This project demonstrates a simple Automated Optical Inspection (AOI)
system for detecting solder defects after wave soldering.

The program compares a golden PCB image with a test PCB image
and highlights possible defects such as solder bridges.

Features:
- Detects solder differences between boards
- Draws red bounding boxes around defects
- Displays defect count
- Provides zoomed inspection view

Files in this project:

detect_solder_defects.py
golden_bottom.jpg
test_bottom.jpg

Run the program with:

python3 detect_solder_defects.py

