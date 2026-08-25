




from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# Load the saved FAISS vector store
def load_vectorstore():

    print("Loading embedding model...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("Embedding model loaded!")

    print("Loading FAISS vector store...")

    vectorstore = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    print("FAISS vector store loaded successfully!")

    return vectorstore


# Search relevant resume chunks
def search_resumes(query, k=3):

    vectorstore = load_vectorstore()

    print(f"\nSearching for: {query}")

    results = vectorstore.similarity_search(
        query,
        k=k
    )

    print(f"\nTop {k} relevant results:\n")

    for i, document in enumerate(results, start=1):

        print("=" * 60)
        print(f"RESULT {i}")
        print("=" * 60)

        print(document.page_content)

        print("\nMetadata:")
        print(document.metadata)


if __name__ == "__main__":

    query = input("\nEnter your resume search query: ")

    search_resumes(query, k=3)