import pdfplumber
import os

def extract_text_from_pdf(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        text = ''
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + '\n'
    return text

if __name__ == "__main__":
    pdfs = ['lotr.pdf', 'two_towers.pdf', 'return_king.pdf', 'hobbit.pdf']
    all_text = ''
    for pdf in pdfs:
        path = f'Task3.2/{pdf}'
        if os.path.exists(path):
            try:
                text = extract_text_from_pdf(path)
                if len(text) > 10000:  # assume if text is long, it's valid
                    all_text += text + '\n'
                    print(f"Extracted {len(text)} chars from {pdf}")
                else:
                    print(f"Skipped {pdf}, too short")
            except Exception as e:
                print(f"Error extracting {pdf}: {e}")
    with open('Task3.2/corpus.txt', 'w', encoding='utf-8') as f:
        f.write(all_text)
    print(f"Total text size: {len(all_text)} characters, {len(all_text)/1024/1024:.2f} MB")