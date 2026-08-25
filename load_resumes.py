from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

RESUME_FOLDER = Path("resumes")


def load_resumes():
    documents = []

    for pdf_file in RESUME_FOLDER.glob("*.pdf"):
        print(f"Loading: {pdf_file.name}")

        loader = PyPDFLoader(str(pdf_file))
        pdf_documents = loader.load()

        documents.extend(pdf_documents)

    return documents


if __name__ == "__main__":

    documents = load_resumes()

    print("\n" + "=" * 60)
    print("RESUME LOADING COMPLETED")
    print(f"Total pages loaded: {len(documents)}")

    if documents:
        print("\nFirst document preview:")
        print(documents[0].page_content[:1000])

        print("\nMetadata:")
        print(documents[0].metadata)