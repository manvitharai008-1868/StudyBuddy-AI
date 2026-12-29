
import re


def split_text_into_chunks(text, chunk_size=1000, overlap=150):
    """Split PDF text into smaller overlapping chunks."""

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk size or overlap.")

    words = re.findall(r"\S+", text)
    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])

        if chunk.strip():
            chunks.append(chunk)

        if end >= len(words):
            break

        start = end - overlap

    return chunks


def retrieve_relevant_chunks(question, chunks, top_k=3):
    """Find chunks containing the most question-related keywords."""

    stop_words = {
        "what", "is", "are", "the", "a", "an", "of", "in",
        "on", "to", "for", "and", "how", "why", "explain"
    }

    keywords = {
        word.lower()
        for word in re.findall(r"\b[a-zA-Z0-9]+\b", question)
        if word.lower() not in stop_words
    }

    if not keywords:
        return chunks[:top_k]

    scored_chunks = []

    for index, chunk in enumerate(chunks):
        chunk_words = re.findall(r"\b[a-zA-Z0-9]+\b", chunk.lower())
        score = sum(chunk_words.count(word) for word in keywords)

        if score > 0:
            scored_chunks.append((score, index, chunk))

    scored_chunks.sort(key=lambda item: (-item[0], item[1]))

    return [
        chunk for score, index, chunk in scored_chunks[:top_k]
    ]
