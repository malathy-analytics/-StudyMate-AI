import fitz


def extract_text(uploaded_file):

    file_name = uploaded_file.name

    file_bytes = uploaded_file.getvalue()

    # PDF processing
    if file_name.lower().endswith(".pdf"):

        document = fitz.open(
            stream=file_bytes,
            filetype="pdf"
        )

        pages = []

        for page_number, page in enumerate(document, start=1):

            text = page.get_text("text").strip()

            if text:
                pages.append({
                    "page": page_number,
                    "text": text
                })

        document.close()

        return pages

    # Text file processing
    elif file_name.lower().endswith(".txt"):

        text = file_bytes.decode(
            "utf-8",
            errors="replace"
        )

        return [{
            "page": 1,
            "text": text
        }]

    else:
        raise ValueError("Unsupported file format")


def get_full_text(pages):

    return "\n\n".join(
        page["text"] for page in pages
    )