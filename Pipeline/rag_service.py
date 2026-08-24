import os

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


class RAGService:

    def __init__(self, document_path: str, index_path: str):

        self.document_path = document_path

        self.index_path = index_path

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.vector_store = None

    def load_documents(self):

        loader = PyPDFDirectoryLoader(
            self.document_path
        )

        documents = loader.load()

        return documents

    def create_index(self):

        documents = self.load_documents()

        if not documents:
            raise ValueError(
                "No financial documents found."
            )

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=100
        )

        chunks = splitter.split_documents(
            documents
        )

        self.vector_store = FAISS.from_documents(
            chunks,
            self.embeddings
        )

        os.makedirs(
            self.index_path,
            exist_ok=True
        )

        self.vector_store.save_local(
            self.index_path
        )

    def load_index(self):

        self.vector_store = FAISS.load_local(
            self.index_path,
            self.embeddings,
            allow_dangerous_deserialization=True
        )

    def retrieve(self, query: str, k: int = 4):

        if self.vector_store is None:

            self.load_index()

        documents = self.vector_store.similarity_search(
            query,
            k=k
        )

        return documents