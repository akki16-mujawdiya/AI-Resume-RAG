






from dotenv import load_dotenv

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate


# Load .env file
load_dotenv()


# --------------------------------------------------
# LOAD VECTOR STORE
# --------------------------------------------------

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

    print("FAISS vector store loaded!")

    return vectorstore


# --------------------------------------------------
# CREATE RAG COMPONENTS
# --------------------------------------------------

def create_rag_chain():

    vectorstore = load_vectorstore()

    # Search top 10 relevant resume chunks
    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 10}
    )

    # Gemini model
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.6-flash"
    )

    # Prompt
    prompt = ChatPromptTemplate.from_template(
        """
You are an AI Resume Assistant.

You have access to resume information.

Answer the user's question using ONLY the resume
information provided below.

If the user asks for the best candidate,
compare the candidates using their skills,
education, experience, projects and job role.

Do not invent information.

If the information is not available, say:

Information not available in the provided resumes.

RESUME INFORMATION:

{context}

USER QUESTION:

{question}

Give a clear and professional answer.
"""
    )

    return retriever, llm, prompt


# --------------------------------------------------
# ASK QUESTION
# --------------------------------------------------

def ask_question(question):

    retriever, llm, prompt = create_rag_chain()

    print("\nSearching relevant resumes...")

    # Find relevant resume chunks
    documents = retriever.invoke(question)

    print(f"Found {len(documents)} relevant resume chunks.")

    # Create context
    context = ""

    for document in documents:

        context += document.page_content
        context += "\n\n"

    # Create final prompt
    final_prompt = prompt.format(
        context=context,
        question=question
    )

    print("Generating answer...")

    # Ask Gemini
    response = llm.invoke(final_prompt)

    # Extract answer
    if isinstance(response.content, list):

        answer = ""

        for item in response.content:

            if isinstance(item, dict):

                if item.get("type") == "text":

                    answer += item.get("text", "")

    else:

        answer = response.content

    return answer


# --------------------------------------------------
# RUN FROM TERMINAL
# --------------------------------------------------

if __name__ == "__main__":

    question = input(
        "\nEnter your resume question: "
    )

    answer = ask_question(question)

    print("\n" + "=" * 60)
    print("AI RESUME ASSISTANT")
    print("=" * 60)

    print(answer)