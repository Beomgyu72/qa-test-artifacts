import re
import unicodedata


def slugify(text: str) -> str:
    """
    Convert text into a URL-friendly slug:
    - lowercases
    - converts unicode to closest ASCII
    - replaces non-alphanumeric runs with single '-'
    - strips leading/trailing '-'
    """
    if text is None:
        raise TypeError("text must be a string, not None")

    # Normalize unicode -> ASCII approximation
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")

    lowered = ascii_text.lower().strip()
    # Replace any run of non [a-z0-9] with '-'
    slug = re.sub(r"[^a-z0-9]+", "-", lowered)
    slug = slug.strip("-")
    return slug
