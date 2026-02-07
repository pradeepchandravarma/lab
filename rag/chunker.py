from pypdf import PdfReader
import tiktoken

ENCODER = tiktoken.get_encoding("cl100k_base")

def chunk_text(text, max_tokens=500, overlap=50):
    tokens = ENCODER.encode(text)
    chunks = []

    i = 0
    while i < len(tokens):
        chunk_tokens = tokens[i : i + max_tokens]
        chunks.append(ENCODER.decode(chunk_tokens))
        i += max_tokens - overlap

    return chunks

def load_and_chunk_pdf(path):
    reader = PdfReader(path)
    full_text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            full_text += page_text + "\n"

    return chunk_text(full_text)
