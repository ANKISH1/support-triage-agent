import os
import re


def tokenize(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def clean_doc(text):
    text = re.sub(r"(?s)^---\n.*?\n---\n*", "", text)

    cleaned_lines = []
    skip_related = False
    for line in text.splitlines():
        stripped = line.strip()

        if stripped.lower().startswith("## related articles"):
            skip_related = True
            continue

        if skip_related:
            continue

        if not stripped or stripped.startswith("#") or stripped.lower().startswith("_last "):
            continue

        cleaned_lines.append(stripped)

    return "\n".join(cleaned_lines)


def load_docs_by_company(company):
    company = (company or "").strip().lower()
    folder_path = os.path.join("data", company)

    docs = []

    if not os.path.exists(folder_path):
        return docs

    for root, _, filenames in os.walk(folder_path):
        for filename in filenames:
            if not filename.endswith(".md") or "index" in filename.lower():
                continue

            file_path = os.path.join(root, filename)

            with open(file_path, "r", encoding="utf-8") as f:
                docs.append(clean_doc(f.read()))

    return docs


def get_best_doc(text, docs):
    text_words = text.lower().split()
    text_set = set(text_words)

    # create 2-word phrases
    text_phrases = set(
        [" ".join(text_words[i:i+2]) for i in range(len(text_words)-1)]
    )

    best_doc = None
    best_score = 0

    for doc in docs:
        STOPWORDS = {
        "i","me","my","to","the","a","and","is","are","was","were",
        "please","can","you","help","with","of","in","on","for"
    }

    GENERIC = {"claude", "hackerrank", "visa"}

    words = [w for w in text.lower().split() if w not in STOPWORDS]
    words = [w for w in words if w not in GENERIC]

    text_set = set(words)

    best_doc = None
    best_score = 0

    for doc in docs:
        doc_lower = doc.lower()
        doc_words = set(doc_lower.split())

        score = len(text_set & doc_words)

        # phrase boost
        for i in range(len(words)-1):
            phrase = words[i] + " " + words[i+1]
            if phrase in doc_lower:
                score += 3

        # penalize generic docs
        if "release" in doc_lower or "ai is changing" in doc_lower:
            score -= 5

        if score > best_score:
            best_score = score
            best_doc = doc
            
    return best_doc        
