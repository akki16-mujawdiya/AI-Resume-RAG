from chunk_resumes import chunk_resumes
from langchain_huggingface import HuggingFaceEmbeddings


def create_embeddings():
    # Load resume chunks
    chunks = chunk_resumes()

    print(f"\nTotal chunks available: {len(chunks)}")

    # Create embedding model
    print("\nLoading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Embedding model loaded successfully!")

    # Create embedding for first chunk as a test
    print("\nCreating test embedding...")

    vector = embeddings.embed_query(chunks[0].page_content)

    print("Embedding created successfully!")
    print(f"Vector dimensions: {len(vector)}")
    print(f"First 10 values: {vector[:10]}")

    return embeddings, chunks


if __name__ == "__main__":
    create_embeddings()