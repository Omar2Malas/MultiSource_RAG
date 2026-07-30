import requests
from bs4 import BeautifulSoup
from langchain_core.documents import Document

def fetch_html(url: str) -> str:
    """
    Sends an HTTP request to the given URL and returns the raw HTML
    as a string. Raises an error if the request fails (bad URL,
    server error, timeout, etc.) instead of silently returning nothing.
    """
    headers = {
        # Some sites block requests that don't look like they come
        # from a real browser - this header makes the request look
        # like it's coming from one.
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()  # raises an exception if status is not 200 OK

    return response.text



def clean_html(html: str) -> str:
    """
    Takes raw HTML and returns just the readable article text,
    with navigation, scripts, and other non-content noise removed.
    Written specifically for Wikipedia's page structure.
    """
    soup = BeautifulSoup(html, "html.parser")

    # Wikipedia always puts the actual article text inside this div.
    content_div = soup.find("div", id="mw-content-text")

    if content_div is None:
        raise ValueError("Could not find main content on this page.")

    # Remove elements that are not real article content,
    # even though they live inside the content div.
    for tag in content_div.find_all(["script", "style", "sup", "table"]):
        tag.decompose()

    # get_text() pulls out only the plain text, dropping all tags.
    # separator="\n" keeps paragraphs on separate lines instead of
    # jamming everything into one giant run-on string.
    text = content_div.get_text(separator="\n")

    # Collapse multiple blank lines into one, and strip extra whitespace.
    lines = [line.strip() for line in text.split("\n")]
    lines = [line for line in lines if line]
    return "\n".join(lines)

def load_url_as_document(url: str) -> list[Document]:
    """
    Fetches a URL, cleans it, and wraps the result as a LangChain
    Document - same shape as what read_pdf() produces - so it can
    go through the same chunker and vector store code.
    """
    html = fetch_html(url)
    text = clean_html(html)
    document = Document(
        page_content=text,
        metadata={"source": url},
    )

    return [document]