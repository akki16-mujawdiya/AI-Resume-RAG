from load_resumes import load_resumes
from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_resumes():
    # Load all resume documents
    documents = load_resumes()

    print(f"Total pages loaded: {len(documents)}")

    # Create text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    # Split documents into chunks
    chunks = text_splitter.split_documents(documents)

    print("\n" + "=" * 60)
    print("RESUME CHUNKING COMPLETED")
    print(f"Total chunks created: {len(chunks)}")

    if chunks:
        print("\nFirst chunk preview:")
        print(chunks[0].page_content)

        print("\nFirst chunk metadata:")
        print(chunks[0].metadata)

    return chunks


if __name__ == "__main__":
    chunk_resumes()