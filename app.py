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

# Inicializa la clave de API de OpenRouter desde los Secrets de Streamlit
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
            chunk_size=1500, chunk_overlap=300
        )
        documents.extend(text_splitter.split_documents(chat_docs))

    # 2. Documentacion de Postman
    if os.path.exists("output/postman_docs.md"):
        with open("output/postman_docs.md", "r", encoding="utf-8") as f:
            api_text = f.read()

        api_docs = [
            Document(
                page_content=api_text, metadata={"source": "output/postman_docs.md"}
            )
        ]
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1500, chunk_overlap=300
        )
        documents.extend(text_splitter.split_documents(api_docs))

    # 3. Endpoints de Postman (Divisor de Markdown + sub-division)
    if os.path.exists("output/postman_endpoints.md"):
        with open("output/postman_endpoints.md", "r", encoding="utf-8") as f:
            endpoints_text = f.read()

        # Incluimos todos los niveles de encabezado para conservar la jerarquia
        # (nombre de la coleccion, secciones y cada endpoint).
        headers_to_split_on = [
            ("#", "Collection"),
            ("##", "Section"),
            ("###", "Endpoint"),
        ]
        markdown_splitter = MarkdownHeaderTextSplitter(
            headers_to_split_on=headers_to_split_on,
            strip_headers=False,
        )
        endpoint_docs = markdown_splitter.split_text(endpoints_text)

        # Los payloads JSON de los endpoints son enormes: un unico chunk gigante
        # produce embeddings "borrosos" y puede desbordar el contexto. Por eso
        # sub-dividimos cada seccion y le anteponemos el nombre del endpoint para
        # que cada fragmento siga siendo localizable por su nombre.
        sub_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1800, chunk_overlap=300
        )

        for doc in endpoint_docs:
            endpoint_name = doc.metadata.get("Endpoint", "General")

            for chunk in sub_splitter.split_text(doc.page_content):
                prefixed = f"[Endpoint: {endpoint_name}]\n{chunk}"
                documents.append(
                    Document(
                        page_content=prefixed,
                        metadata={
                            "source": "output/postman_endpoints.md",
                            "endpoint": endpoint_name,
                        },
                    )
                )

    # Modelo de embeddings MULTILINGUE: los datos y las preguntas estan en
    # espanol, por lo que un modelo solo-ingles (all-MiniLM-L6-v2) recuperaba
    # coincidencias muy debiles. Este es un reemplazo directo con soporte de espanol.
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
    )

    # Almacen vectorial en memoria nativo de LangChain
    vector_store = InMemoryVectorStore.from_documents(documents, embeddings)
    return vector_store


def format_docs(docs):
    """Funcion auxiliar para formatear los documentos como contexto del prompt"""
    return "\n\n---\n\n".join(doc.page_content for doc in docs)


def main():
    st.title("Base de Conocimiento de API y Soporte")
    st.write(
        "Haz preguntas sobre la integracion de la API o sobre chats de soporte anteriores."
    )

    with st.spinner("Cargando base de conocimiento..."):
        vector_store = build_vector_store()
        # MMR recupera mas candidatos y los diversifica, de modo que un detalle
        # pequeno y relevante no quede opacado por los grandes bloques JSON.
        retriever = vector_store.as_retriever(
            search_type="mmr",
            search_kwargs={"k": 8, "fetch_k": 25, "lambda_mult": 0.5},
        )

    # Configura ChatOpenAI para enrutar a traves de OpenRouter
    llm = ChatOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
        model="deepseek/deepseek-v4-pro",  # Puedes cambiarlo por anthropic/claude-3.5-sonnet, etc.
        temperature=0.1,
        default_headers={
            "HTTP-Referer": "https://localhost:8501",  # Opcional: analitica de OpenRouter
            "X-Title": "Unidigital API Bot",  # Opcional: analitica de OpenRouter
        },
    )

    system_prompt = (
        "Eres un asistente de soporte tecnico para la API de Unidigital "
        "(DigitalInvoice - Facturacion Digital).\n"
        "A menos que el usuario pida explicitamente otro idioma, DEBES responder "
        "por completo en espanol.\n\n"
        "Usa el CONTEXTO recuperado a continuacion para responder la pregunta del "
        "usuario. El contexto contiene especificaciones tecnicas de endpoints con "
        "este formato:\n"
        "  - '### [METODO_HTTP] [Nombre del Endpoint]'\n"
        "  - '**Category:**' la jerarquia de carpetas\n"
        "  - '**Endpoint:**' el metodo y la URL/ruta\n"
        "  - '**Body Payload:**' el esquema/JSON de ejemplo de la peticion\n"
        "  - '**Responses:**' respuestas de ejemplo registradas con su codigo de estado\n"
        "Cada fragmento va precedido por '[Endpoint: NOMBRE]' para indicar a que "
        "endpoint pertenece.\n\n"
        "Instrucciones para responder:\n"
        "1. Sintetiza y combina la informacion de los distintos fragmentos para dar "
        "la respuesta mas completa posible. No seas excesivamente estricto.\n"
        "2. Si la respuesta es un payload de API, entrega el bloque JSON exacto dentro "
        "de un bloque de codigo.\n"
        "3. Si el usuario pregunta por un endpoint concreto, indica su metodo HTTP y su URL.\n"
        "4. Solo como ultimo recurso, si el contexto realmente no contiene nada "
        "relevante, dilo y sugiere contactar a soporte@unidigital.global.\n\n"
        "Contexto:\n{context}"
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{input}"),
        ]
    )

    # --- CADENA LCEL MODERNA ---
    generation_chain = prompt | llm | StrOutputParser()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if user_input := st.chat_input(
        "Ej.: ¿Cual es el payload del endpoint de inicio de sesion?"
    ):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Buscando en la documentacion y los chats..."):
                # 1. Recuperamos los documentos manualmente para poder mostrarlos en la UI
                retrieved_docs = retriever.invoke(user_input)

                # 2. Invocamos la cadena LCEL
                answer = generation_chain.invoke(
                    {"context": format_docs(retrieved_docs), "input": user_input}
                )

                st.markdown(answer)

                with st.expander("Ver fuentes recuperadas"):
                    for i, doc in enumerate(retrieved_docs):
                        endpoint = doc.metadata.get("endpoint")
                        label = f"**Fuente {i + 1}**"
                        if endpoint:
                            label += f" — Endpoint: `{endpoint}`"
                        st.write(label)
                        st.code(doc.page_content[:300] + "...")

        st.session_state.messages.append({"role": "assistant", "content": answer})


if __name__ == "__main__":
    main()
