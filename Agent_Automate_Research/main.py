import re
import urllib.parse
import time

import numpy as np
import requests
from bs4 import BeautifulSoup
from ddgs import DDGS
from sentence_transformers import SentenceTransformer


SEARCH_RESULTS = 6
PASSAGES_PER_PAGE = 4
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
TOP_PASSAGES = 5
SUMMARY_SENTENCES = 3
TIMEOUT = 8


def unwrap_ddg(url):
    """If DuckDuckGo returns a redirect wrapper, extract the real URL."""
    try:
        parsed = urllib.parse.urlparse(url)

        if "duckduckgo.com" in parsed.netloc:
            query_params = urllib.parse.parse_qs(parsed.query)
            redirected_url = query_params.get("uddg")

            if redirected_url:
                return urllib.parse.unquote(redirected_url[0])

    except Exception:
        pass

    return url


def search_web(query, max_results=SEARCH_RESULTS):
    """Search the web and return a list of URLs."""
    urls = []

    with DDGS() as ddgs:
        for result in ddgs.text(query, max_results=max_results):
            url = result.get("href") or result.get("url")

            if not url:
                continue

            url = unwrap_ddg(url)
            urls.append(url)

    return urls


def fetch_text(url, timeout=TIMEOUT):
    """Fetch and clean text content from a URL."""
    headers = {"User-Agent": "Mozilla/5.0 (research-agent)"}

    try:
        response = requests.get(
            url,
            timeout=timeout,
            headers=headers,
            allow_redirects=True,
        )

        if response.status_code != 200:
            return ""

        content_type = response.headers.get("content-type", "")
        if "html" not in content_type.lower():
            return ""

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove unwanted tags.
        for tag in soup(
            [
                "script",
                "style",
                "noscript",
                "header",
                "footer",
                "svg",
                "iframe",
                "nav",
                "aside",
            ]
        ):
            tag.extract()

        # Get all paragraph text.
        paragraphs = [
            paragraph.get_text(" ", strip=True)
            for paragraph in soup.find_all("p")
        ]
        text = " ".join(paragraph for paragraph in paragraphs if paragraph)

        if text.strip():
            return re.sub(r"\s+", " ", text).strip()

        # Fallback if the page has no <p> tags.
        meta = soup.find(
            "meta",
            attrs={"name": "description"},
        ) or soup.find(
            "meta",
            attrs={"property": "og:description"},
        )

        if meta and meta.get("content"):
            return meta["content"].strip()

        if soup.title and soup.title.string:
            return soup.title.string.strip()

    except Exception:
        return ""

    return ""


def chunk_passages(text, max_words=120):
    """Split long text into smaller passages."""
    words = text.split()

    if not words:
        return []

    chunks = []
    index = 0

    while index < len(words):
        chunk = words[index : index + max_words]
        chunks.append(" ".join(chunk))
        index += max_words

    return chunks


def split_sentences(text):
    """A simple sentence splitter."""
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [part.strip() for part in parts if part.strip()]


class ShortResearchAgent:
    def __init__(self, embed_model=EMBEDDING_MODEL):
        print(f"Loading embedder: {embed_model}...")
        # This downloads the model on first run.
        self.embedder = SentenceTransformer(embed_model)

    def run(self, query):
        start = time.time()

        # 1. Search.
        urls = search_web(query)
        print(f"Found {len(urls)} urls.")

        # 2. Fetch and chunk.
        docs = []

        for url in urls:
            text = fetch_text(url)

            if not text:
                continue

            chunks = chunk_passages(text, max_words=120)

            for chunk in chunks[:PASSAGES_PER_PAGE]:
                docs.append({"url": url, "passage": chunk})

        if not docs:
            print("No documents fetched.")
            return {
                "query": query,
                "passages": [],
                "summary": "",
            }

        texts = [doc["passage"] for doc in docs]
        text_embeddings = self.embedder.encode(
            texts,
            convert_to_numpy=True,
            show_progress_bar=False,
        )
        query_embedding = self.embedder.encode(
            [query],
            convert_to_numpy=True,
        )[0]

        # 3. Rank passages by similarity.
        def cosine(a, b):
            return np.dot(a, b) / (
                np.linalg.norm(a) * np.linalg.norm(b) + 1e-10
            )

        similarities = [
            cosine(embedding, query_embedding)
            for embedding in text_embeddings
        ]
        top_indices = np.argsort(similarities)[::-1][:TOP_PASSAGES]

        top_passages = [
            {
                "url": docs[index]["url"],
                "passage": docs[index]["passage"],
                "score": float(similarities[index]),
            }
            for index in top_indices
        ]

        # 4. Create an extractive summary.
        sentences = []

        for passage in top_passages:
            for sentence in split_sentences(passage["passage"]):
                sentences.append({
                    "sent": sentence,
                    "url": passage["url"],
                })

        if not sentences:
            summary = "No summary could be generated."
        else:
            sentence_texts = [sentence["sent"] for sentence in sentences]
            sentence_embeddings = self.embedder.encode(
                sentence_texts,
                convert_to_numpy=True,
                show_progress_bar=False,
            )
            sentence_similarities = [
                cosine(embedding, query_embedding)
                for embedding in sentence_embeddings
            ]

            top_sentence_indices = np.argsort(sentence_similarities)[
                ::-1
            ][:SUMMARY_SENTENCES]
            chosen_sentences = [
                sentences[index] for index in top_sentence_indices
            ]

            # Deduplicate and format.
            seen = set()
            lines = []

            for sentence in chosen_sentences:
                key = sentence["sent"].lower()[:80]

                if key in seen:
                    continue

                seen.add(key)
                lines.append(
                    f'{sentence["sent"]} (Source: {sentence["url"]})'
                )

            summary = " ".join(lines)

        elapsed = time.time() - start

        return {
            "query": query,
            "passages": top_passages,
            "summary": summary,
            "time": elapsed,
        }


if __name__ == "__main__":
    agent = ShortResearchAgent()
    query = "What causes urban heat islands and how can cities reduce them?"

    print(f"Running query: {query}\n")
    output = agent.run(query)

    print("\nTop passages:")

    for passage in output["passages"]:
        print(
            f"- score {passage['score']:.3f} "
            f"src {passage['url']}\n"
            f"  {passage['passage'][:200]}...\n"
        )

    print("--- Extractive summary ---")
    print(output["summary"])
    print("--------------------------")
    print(f"\nDone in {output['time']:.1f}s")