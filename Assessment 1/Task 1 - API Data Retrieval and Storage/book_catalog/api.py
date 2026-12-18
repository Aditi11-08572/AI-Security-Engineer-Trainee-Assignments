"""Fetch and normalize book records from the Open Library Search API."""

import requests

SEARCH_URL = "https://openlibrary.org/search.json"
REQUEST_TIMEOUT_SECONDS = 15


class BookApiError(Exception):
    """Raised when the book API cannot return usable data."""


def validate_search(query, limit):
    """Return a stripped query, or raise ValueError for bad arguments."""
    cleaned_query = (query or "").strip()
    if not cleaned_query:
        raise ValueError("Search query cannot be empty.")
    if limit < 1:
        raise ValueError("Limit must be at least 1.")
    return cleaned_query


def fetch_books(query, limit=10):
    """Return a list of books matching *query*.

    Each book is a dict with title, author, and publication_year.
    Records that have no title are skipped.
    """
    cleaned_query = validate_search(query, limit)

    params = {
        "q": cleaned_query,
        "limit": limit,
        "fields": "title,author_name,first_publish_year",
    }

    try:
        response = requests.get(
            SEARCH_URL,
            params=params,
            timeout=REQUEST_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
    except requests.Timeout as exc:
        raise BookApiError("The book API timed out. Try again in a moment.") from exc
    except requests.RequestException as exc:
        raise BookApiError(f"Could not reach the book API: {exc}") from exc

    try:
        payload = response.json()
    except ValueError as exc:
        raise BookApiError("The book API returned a response that is not JSON.") from exc

    documents = payload.get("docs")
    if not isinstance(documents, list):
        raise BookApiError("The book API response did not include a list of books.")

    books = []
    for document in documents:
        book = normalize_book(document)
        if book is not None:
            books.append(book)
    return books


def normalize_book(document):
    """Turn one API document into a storage-ready book, or None if unusable."""
    if not isinstance(document, dict):
        return None

    title = document.get("title")
    if not isinstance(title, str) or not title.strip():
        return None

    return {
        "title": title.strip(),
        "author": _author_name(document.get("author_name")),
        "publication_year": _publication_year(document.get("first_publish_year")),
    }


def _author_name(raw_authors):
    if isinstance(raw_authors, list):
        names = [str(name).strip() for name in raw_authors if str(name).strip()]
        if names:
            return ", ".join(names)
    elif isinstance(raw_authors, str) and raw_authors.strip():
        return raw_authors.strip()
    return "Unknown"


def _publication_year(raw_year):
    # bool is a subclass of int, so reject it explicitly.
    if isinstance(raw_year, bool) or not isinstance(raw_year, int):
        return None
    if raw_year < 0 or raw_year > 9999:
        return None
    return raw_year
