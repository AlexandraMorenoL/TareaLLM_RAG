import os
from dotenv import load_dotenv

from pinecone import Pinecone

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_pinecone import PineconeVectorStore
from langchain.chains import RetrievalQA

load_dotenv()

def get_vector_store():
    api_key = os.getenv("PINECONE_API_KEY")
    if not api_key:
        raise ValueError("PINECONE_API_KEY no está definida.")

    pc = Pinecone(api_key=api_key)
    index_name = os.getenv("PINECONE_INDEX_NAME", "rag-langchain-demo")
    namespace = os.getenv("PINECONE_NAMESPACE", "default")

    index = pc.Index(index_name)

    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

    vector_store = PineconeVectorStore(
        index=index,
        embedding=embeddings,
        text_key="text",
        namespace=namespace,
    )
    return vector_store

def main():
    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY no está definida.")

    vector_store = get_vector_store()
    retriever = vector_store.as_retriever(search_kwargs={"k": 4})

    llm = ChatOpenAI(
        model="gpt-4o-mini",  # puedes cambiarlo por otro modelo disponible
        temperature=0.2,
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True,
        chain_type="stuff",
    )

    print("=== RAG Demo (LangChain + Pinecone + OpenAI) ===")
    print("Escribe una pregunta (o 'exit' para salir):")

    while True:
        question = input("\nPregunta: ")
        if question.lower() in ["exit", "salir", "quit"]:
            break

        result = qa_chain.invoke({"query": question})
        answer = result["result"]
        sources = result.get("source_documents", [])

        print("\n--- Respuesta ---\n")
        print(answer)

        print("\n--- Documentos usados (resumen) ---")
        for i, doc in enumerate(sources, start=1):
            preview = doc.page_content[:150].replace("\n", " ")
            print(f"[{i}] {preview}...")

if __name__ == "__main__":
    main()
