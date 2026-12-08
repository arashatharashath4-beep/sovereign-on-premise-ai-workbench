import json
import math
import urllib.request
from pypdf import PdfReader

EMBED_URL = "http://127.0.0.1:11434/api/embeddings"
EMBED_MODEL = "nomic-embed-text"

def extract_text_from_file(uploaded_file) -> str:
    """Function to extract text from PDF or TXT files."""
    if uploaded_file.name.lower().endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages)
    else:
        return uploaded_file.read().decode("utf-8", errors="ignore")

def chunk_text(text: str, chunk_size: int = 600, overlap: int = 100) -> list:
    """Splits a large document into smaller chunks."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

def get_embedding(text: str) -> list:
    """Converts a sentence into numbers (Vector) using the nomic-embed-text model."""
    payload = {"model": EMBED_MODEL, "prompt": text}
    req = urllib.request.Request(
        EMBED_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        result = json.loads(resp.read().decode("utf-8"))
        return result["embedding"]

def cosine_similarity(vec1: list, vec2: list) -> float:
    """Calculates the similarity between two vectors."""
    dot = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(a * a for a in vec1))
    norm2 = math.sqrt(sum(b * b for b in vec2))
    return dot / (norm1 * norm2) if norm1 and norm2 else 0.0

def build_knowledge_base(uploaded_file) -> list:
    """Indexes and stores the uploaded file."""
    raw_text = extract_text_from_file(uploaded_file)
    chunks = chunk_text(raw_text)
    knowledge_base = []
    for chunk in chunks:
        emb = get_embedding(chunk)
        knowledge_base.append({"text": chunk, "embedding": emb})
    return knowledge_base

def search_knowledge_base(query: str, knowledge_base: list, top_k: int = 3) -> list:
    """Searches and retrieves the 3 most relevant sections for a query."""
    if not knowledge_base:
        return []
    query_emb = get_embedding(query)
    scored = []
    for item in knowledge_base:
        score = cosine_similarity(query_emb, item["embedding"])
        scored.append((score, item["text"]))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [text for _, text in scored[:top_k]]
