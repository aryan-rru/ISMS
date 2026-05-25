import logging
from pypdf import PdfReader
import os

pdf_files = ['ISMS_2024_paper.pdf', 'ISMS_2024_repeat.pdf', 'ISMS_2025_paper.pdf', 'ISMS_2025_repeat_paper.pdf']

all_text = ""
for file in pdf_files:
    try:
        reader = PdfReader(file)
        text = f"=== File: {file} ===\n"
        for i, page in enumerate(reader.pages):
            text += page.extract_text() + "\n"
        all_text += text + "\n\n"
    except Exception as e:
        all_text += f"Error reading {file}: {e}\n\n"

with open('extracted_texts.txt', 'w', encoding='utf-8') as f:
    f.write(all_text)
print("Finished extracting text")
