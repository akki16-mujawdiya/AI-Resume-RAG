



from chunk_resumes import chunk_resumes
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def create_vectorstore():

    # Load resume chunks
    chunks = chunk_resumes()

    print(f"\nTotal chunks available: {len(chunks)}")

    # Load embedding model
    print("\nLoading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Embedding model loaded successfully!")

    # Create FAISS vector store
    print("\nCreating FAISS vector store...")

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    print("FAISS vector store created successfully!")

    # Save vector store locally
    vectorstore.save_local("faiss_index")

    print("\nVector store saved successfully!")
    print("Location: faiss_index/")


if __name__ == "__main__":
    create_vectorstore()