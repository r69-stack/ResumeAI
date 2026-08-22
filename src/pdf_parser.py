import pymupdf


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from all pages of a PDF file.

    Args:
        file_path: Path to the PDF file.

    Returns:
        Extracted text as a single string.

    Raises:
        ValueError: If the PDF contains no extractable text.
    """
    document = pymupdf.open(file_path)

    try:
        text_parts = []

        for page in document:
            page_text = page.get_text()
            if page_text:
                text_parts.append(page_text)

        text = "\n".join(text_parts).strip()

    finally:
        document.close()

    if not text:
        raise ValueError(
            "No text could be extracted from this PDF. "
            "The PDF may contain scanned images instead of selectable text."
        )

    return text