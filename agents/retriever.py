from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(
    persist_directory="./db",
    embedding_function=embeddings
)

def retriever_agent(state):

    docs = db.similarity_search(
        state["question"],
        k=3
    )

    print("\nRetrieved Documents:")
    
    for doc in docs:
        print("=" * 50)
        print(doc.page_content[:500])

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    return {"context": context}