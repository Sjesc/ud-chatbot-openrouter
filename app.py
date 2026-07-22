import os

import streamlit as st
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)

# Initialize OpenRouter API Key from Streamlit Secrets
os.environ["OPENROUTER_API_KEY"] = st.secrets["OPENROUTER_API_KEY"]


@st.cache_resource
def build_vector_store():
    documents = []

    # 1. Chats
    if os.path.exists("output/chats.txt"):
        with open("output/chats.txt", "r", encoding="utf-8") as f:
            chat_text = f.read()

        chat_docs = [
            Document(page_content=chat_text, metadata={"source": "output/chats.txt"})
        ]
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000, chunk_overlap=200
        )
        documents.extend(text_splitter.split_documents(chat_docs))

    # 2. Postman Docs
    if os.path.exists("output/postman_docs.md"):
        with open("output/postman_docs.md", "r", encoding="utf-8") as f:
            api_text = f.read()

        api_docs = [
            Document(
                page_content=api_text, metadata={"source": "output/postman_docs.md"}
            )
        ]
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000, chunk_overlap=200
        )
        documents.extend(text_splitter.split_documents(api_docs))

    # 3. Postman Endpoints (Markdown Splitter)
    if os.path.exists("output/postman_endpoints.md"):
        with open("output/postman_endpoints.md", "r", encoding="utf-8") as f:
            endpoints_text = f.read()

        headers_to_split_on = [
            ("###", "Endpoint"),
        ]
        markdown_splitter = MarkdownHeaderTextSplitter(
            headers_to_split_on=headers_to_split_on
        )
        endpoint_docs = markdown_splitter.split_text(endpoints_text)

        # Manually attach source metadata for cleaner UI rendering
        for doc in endpoint_docs:
            doc.metadata["source"] = "output/postman_endpoints.md"

        documents.extend(endpoint_docs)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Replace FAISS with LangChain's native in-memory store
    vector_store = InMemoryVectorStore.from_documents(documents, embeddings)
    return vector_store


def format_docs(docs):
    """Helper function to format documents for the prompt context"""
    return "\n\n".join(doc.page_content for doc in docs)


def main():
    st.title("API & Support Knowledge Base")
    st.write("Ask questions about the API integration or previous support chats.")

    with st.spinner("Loading knowledge base..."):
        vector_store = build_vector_store()
        retriever = vector_store.as_retriever(search_kwargs={"k": 4})

    # Configure ChatOpenAI to route through OpenRouter
    llm = ChatOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
        model="deepseek/deepseek-v4-pro",  # You can swap this to anthropic/claude-3.5-sonnet, etc.
        temperature=0.2,
        default_headers={
            "HTTP-Referer": "https://localhost:8501",  # Optional: OpenRouter analytics
            "X-Title": "Unidigital API Bot",  # Optional: OpenRouter analytics
        },
    )

    system_prompt = (
        "You are a technical support assistant for the Unidigital API.\n"
        "Unless the user explicitly requests another language, you MUST answer entirely in Spanish.\n"
        "Use the following retrieved context to answer the user's question.\n"
        "If the answer is an API payload, provide the exact JSON block.\n"
        "If you don't know the answer, just say that you don't know.\n\n"
        "Context:\n{context}"
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{input}"),
        ]
    )

    # --- MODERN LCEL CHAIN ---
    generation_chain = prompt | llm | StrOutputParser()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if user_input := st.chat_input("E.g., What is the payload for the login endpoint?"):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Searching docs and chats..."):
                # 1. Manually retrieve documents so we can show them in the UI
                retrieved_docs = retriever.invoke(user_input)

                # 2. Invoke the LCEL pipeline
                answer = generation_chain.invoke(
                    {"context": format_docs(retrieved_docs), "input": user_input}
                )

                st.markdown(answer)

                with st.expander("View Retrieved Sources"):
                    for i, doc in enumerate(retrieved_docs):
                        st.write(f"**Source {i + 1}:**")
                        st.code(doc.page_content[:300] + "...")

        st.session_state.messages.append({"role": "assistant", "content": answer})


if __name__ == "__main__":
    main()
