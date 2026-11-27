
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_groq import ChatGroq
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

import tempfile
import os

load_dotenv()
def process_pdf(uploaded_file):

    #Save uploaded PDF temporarily
    with tempfile.TemporaryDirectory() as temp_dir:

        pdf_path = os.path.join(temp_dir, "uploaded.pdf")

        with open(pdf_path, "wb") as f:
            f.write(uploaded_file.getvalue())

        # Load PDF
        loader = PyPDFLoader(pdf_path)
        documents = loader.load()

    #Total pages
    total_pages = len(documents)

    #Text Chunking
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    return chunks, total_pages

def create_embeddings(chunks):

    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001"
    )

    texts = [chunk.page_content for chunk in chunks]

    vectors = embeddings.embed_documents(texts)

    return embeddings, vectors


def create_vector_store(chunks):

    #Initialize Google Embedding Model
    embeddings = GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-001"
    )

    #Store chunks and embeddings in FAISS
    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    return vector_store


def retrieve_documents(vector_store, question):

    #Retrieve top 3 relevant chunks
    retrieved_docs = vector_store.similarity_search(
        query=question,
        k=3
    )

    return retrieved_docs

def generate_answer(question, retrieved_docs):

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0
    )

    context = "\n\n".join(
        doc.page_content for doc in retrieved_docs
    )

    prompt = f"""
    Answer the question using only the provided context.

    If the answer is not available in the context,
    say: I don't know based on the provided document.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = llm.invoke(prompt)

    return response.content

