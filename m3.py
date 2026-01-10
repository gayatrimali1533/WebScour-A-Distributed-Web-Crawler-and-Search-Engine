import os
import math
import string
from bs4 import BeautifulSoup

# ---------------- CONFIG ----------------
PAGES_DIR = "pages"
OUTPUT_DIR = "index_output"
os.makedirs(OUTPUT_DIR, exist_ok=True)
# --------------------------------------


# ---------------- TASK 2: HTML PARSING ----------------
def extract_text_from_html(html_content):
    """Extract only visible text from HTML."""
    soup = BeautifulSoup(html_content, "html.parser")

    # Remove script and style tags
    for tag in soup(["script", "style"]):
        tag.decompose()

    text = soup.get_text(separator=" ")
    return text


# ---------------- TASK 3: CLEAN & TOKENIZE ----------------
def clean_and_tokenize(text):
    """Lowercase, remove punctuation, split into tokens."""
    text = text.lower()

    # Remove punctuation
    for ch in string.punctuation:
        text = text.replace(ch, "")

    tokens = text.split()
    return tokens


# ---------------- TASK 4: TERM FREQUENCY ----------------
def calculate_tf(tokens):
    """Calculate term frequency for a document."""
    tf = {}
    for word in tokens:
        tf[word] = tf.get(word, 0) + 1
    return tf


# ---------------- TASK 5: INVERTED INDEX ----------------
def build_inverted_index(doc_tf_map):
    """Build inverted index from all document TFs."""
    inverted_index = {}

    for doc_id, tf_dict in doc_tf_map.items():
        for word, freq in tf_dict.items():
            if word not in inverted_index:
                inverted_index[word] = []
            inverted_index[word].append((doc_id, freq))

    return inverted_index


# ---------------- IDF CALCULATION ----------------
def calculate_idf(inverted_index, total_docs):
    """Calculate IDF values."""
    idf = {}
    for word, postings in inverted_index.items():
        doc_count = len(postings)
        idf[word] = round(math.log(total_docs / doc_count), 4)
    return idf


# ---------------- MAIN PIPELINE ----------------
def main():
    document_tf = {}
    html_files = os.listdir(PAGES_DIR)

    print(f"[INFO] Total HTML files found: {len(html_files)}")

    # ---- PROCESS EACH HTML FILE ----
    for file_name in html_files:
        file_path = os.path.join(PAGES_DIR, file_name)

        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        text = extract_text_from_html(html)
        tokens = clean_and_tokenize(text)
        tf = calculate_tf(tokens)

        document_tf[file_name] = tf

    # ---- BUILD INVERTED INDEX ----
    inverted_index = build_inverted_index(document_tf)

    # ---- CALCULATE IDF ----
    total_docs = len(document_tf)
    idf = calculate_idf(inverted_index, total_docs)

    # ---- SAVE TO DISK ----
    with open(os.path.join(OUTPUT_DIR, "inverted_index.txt"), "w", encoding="utf-8") as f:
        for word, postings in inverted_index.items():
            f.write(f"{word} : {postings}\n")

    with open(os.path.join(OUTPUT_DIR, "idf.txt"), "w", encoding="utf-8") as f:
        for word, value in idf.items():
            f.write(f"{word} : {value}\n")

    print("[SUCCESS] Milestone 3 completed")
    print(f"[INFO] Inverted index size: {len(inverted_index)} words")


# ---------------- RUN ----------------
if __name__ == "__main__":
    main()
