"""Format saved books for the console."""


def format_books(books):
    """Return a readable multi-line listing of *books*."""
    if not books:
        return "No books are stored."

    lines = [f"Stored books ({len(books)})", ""]
    for number, book in enumerate(books, start=1):
        year = book.get("publication_year")
        year_text = str(year) if year is not None else "Unknown"
        lines.append(f"{number}. {book.get('title', 'Untitled')}")
        lines.append(f"   Author: {book.get('author', 'Unknown')}")
        lines.append(f"   Year:   {year_text}")
        lines.append("")
    return "\n".join(lines).rstrip()
