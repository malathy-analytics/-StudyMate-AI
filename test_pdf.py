from pdf_processor import extract_text, get_full_text

file_path = input("Enter PDF file path: ")

with open(file_path, "rb") as file:
    class UploadedFile:
        name = file_path
        def getvalue(self):
            return file.read()

    uploaded_file = UploadedFile()

    pages = extract_text(uploaded_file)

    print("\nPDF successfully processed!")

    print("Total pages extracted:", len(pages))

    print("\nExtracted content:")

    print(get_full_text(pages)[:1000])