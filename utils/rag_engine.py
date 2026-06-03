"""
rag_engine.py
─────────────────────────────────────────────────────────────────────────────
RAG pipeline using:
  - sentence-transformers  (free, runs locally) for embeddings
  - Pinecone Starter        (free, no credit card) as vector store
  - pypdf                   (free) for PDF text extraction

On first call, it:
  1. Reads all PDFs from the docs/ folder
  2. Splits them into chunks
  3. Embeds them with sentence-transformers
  4. Upserts into a Pinecone index named "techassist-kb"

After that, it retrieves the top-k most relevant chunks for each user query.
─────────────────────────────────────────────────────────────────────────────
"""
from __future__ import annotations
import os, re, time, hashlib
import streamlit as st

# ── lazy imports so app starts even if packages not yet installed ─────────────
def _get_pc():
    from pinecone import Pinecone, ServerlessSpec
    return Pinecone, ServerlessSpec

def _get_st_model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("all-MiniLM-L6-v2")

def _get_pypdf():
    from pypdf import PdfReader
    return PdfReader


INDEX_NAME  = "techassist-kb"
EMBED_DIM   = 384          # all-MiniLM-L6-v2 output dimension
CHUNK_SIZE  = 400          # characters per chunk
CHUNK_OVER  = 80           # overlap between chunks
TOP_K       = 3            # how many chunks to return per query
DOCS_DIR    = os.path.join(os.path.dirname(__file__), "..", "docs")


#  Text extraction 
def _extract_pdf_text(path: str) -> str:
    PdfReader = _get_pypdf()
    reader = PdfReader(path)
    return "\n".join(
        page.extract_text() or "" for page in reader.pages
    )


def _chunk_text(text: str, source: str) -> list[dict]:
    """Split text into overlapping chunks and return list of dicts."""
    chunks = []
    text = re.sub(r"\s+", " ", text).strip()
    start = 0
    while start < len(text):
        end = min(start + CHUNK_SIZE, len(text))
        chunk = text[start:end].strip()
        if len(chunk) > 60:          # skip tiny fragments
            uid = hashlib.md5(f"{source}-{start}".encode()).hexdigest()[:16]
            chunks.append({"id": uid, "text": chunk, "source": source})
        start += CHUNK_SIZE - CHUNK_OVER
    return chunks


#  Pinecone helpers 
def _get_index(pc, ServerlessSpec):
    existing = [i.name for i in pc.list_indexes()]
    if INDEX_NAME not in existing:
        pc.create_index(
            name=INDEX_NAME,
            dimension=EMBED_DIM,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1"),
        )
        # Wait for index to be ready
        for _ in range(30):
            info = pc.describe_index(INDEX_NAME)
            if info.status.get("ready", False):
                break
            time.sleep(2)
    return pc.Index(INDEX_NAME)


# ── Public API 
@st.cache_resource(show_spinner=False)
def load_rag_engine(pinecone_api_key: str):
    """
    Initialises the RAG engine once per Streamlit session.
    Returns (index, embed_model, status_message).
    """
    try:
        Pinecone, ServerlessSpec = _get_pc()
        pc = Pinecone(api_key=pinecone_api_key)
        index = _get_index(pc, ServerlessSpec)
        embed_model = _get_st_model()

        # Check if index already has vectors (avoid re-uploading every restart)
        stats = index.describe_index_stats()
        total_vectors = stats.get("total_vector_count", 0)

        if total_vectors == 0:
            # Load and index all PDFs
            docs_path = os.path.abspath(DOCS_DIR)
            pdf_files = [f for f in os.listdir(docs_path) if f.endswith(".pdf")]
            all_chunks = []
            for pdf in pdf_files:
                text = _extract_pdf_text(os.path.join(docs_path, pdf))
                chunks = _chunk_text(text, pdf.replace(".pdf", "").replace("_", " ").title())
                all_chunks.extend(chunks)

            if all_chunks:
                texts = [c["text"] for c in all_chunks]
                embeddings = embed_model.encode(texts, batch_size=32, show_progress_bar=False)
                vectors = [
                    {
                        "id": c["id"],
                        "values": emb.tolist(),
                        "metadata": {"text": c["text"], "source": c["source"]},
                    }
                    for c, emb in zip(all_chunks, embeddings)
                ]
                # Upsert in batches of 100
                for i in range(0, len(vectors), 100):
                    index.upsert(vectors=vectors[i:i+100])

            return index, embed_model, f"RAG ready — {len(all_chunks)} chunks indexed from {len(pdf_files)} policy documents."
        else:
            return index, embed_model, f"RAG ready — {total_vectors} chunks already in Pinecone index."

    except Exception as e:
        return None, None, f"RAG unavailable: {str(e)}"


def retrieve_context(query: str, index, embed_model, top_k: int = TOP_K) -> str:
    """
    Given a user query, return the most relevant policy text chunks
    as a formatted string to prepend to the Gemini prompt.
    """
    if index is None or embed_model is None:
        return ""
    try:
        q_emb = embed_model.encode([query])[0].tolist()
        results = index.query(vector=q_emb, top_k=top_k, include_metadata=True)
        matches = results.get("matches", [])
        if not matches:
            return ""
        context_parts = []
        for m in matches:
            score = m.get("score", 0)
            if score < 0.25:          # ignore very low-relevance matches
                continue
            meta = m.get("metadata", {})
            source = meta.get("source", "Policy Document")
            text = meta.get("text", "")
            context_parts.append(f"[Source: {source}]\n{text}")
        if not context_parts:
            return ""
        return "RELEVANT POLICY CONTEXT:\n" + "\n\n".join(context_parts) + "\n\n---\n"
    except Exception:
        return ""
