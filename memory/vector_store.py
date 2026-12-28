# from langchain_community.vectorstores import FAISS
# from langchain_community.embeddings import OllamaEmbeddings

# def create_vector_store(text_chunks):
#     embeddings = OllamaEmbeddings(model="llama3")
#     vectorstore = FAISS.from_texts(text_chunks, embeddings)
#     return vectorstore

from langchain_ollama import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

def create_vector_store(text_chunks):
    embeddings = OllamaEmbeddings(model="llama3")
    vectorstore = FAISS.from_texts(text_chunks, embeddings)
    return vectorstore
