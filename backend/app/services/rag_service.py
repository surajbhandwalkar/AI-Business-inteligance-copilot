import random

# Simple in-memory placeholder for embeddings + search
_DOCS = []


def upsert_documents(docs):
    _DOCS.clear()
    for d in docs:
        text = d['text'] if isinstance(d, dict) else str(d)
        doc_id = d.get('id') if isinstance(d, dict) else str(len(_DOCS))
        _DOCS.append({'id': doc_id, 'text': text, 'vec': _embed(text)})


def clear_index():
    _DOCS.clear()


def index_size():
    return len(_DOCS)


def _embed(text):
    # placeholder: deterministic pseudo-random vector
    random.seed(hash(text) & 0xFFFFFFFF)
    return [random.random() for _ in range(32)]


def search(query, top_k=5):
    qv = _embed(query)
    # naive similarity = dot product
    def sim(d):
        return sum(a * b for a, b in zip(qv, d['vec']))
    scored = sorted(_DOCS, key=sim, reverse=True)[:top_k]
    return [{'id': d['id'], 'text': d['text']} for d in scored]


def answer_query(query):
    # simple RAG: return top doc text + canned reply
    results = search(query, top_k=1)
    if not results:
        return "I don't have context yet. Upload data to the RAG index."
    return f"Found context: {results[0]['text'][:200]}"
