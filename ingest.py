import os
from dotenv import load_dotenv
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, StorageContext
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
import chromadb

load_dotenv()

# Load your docs from /docs folder
documents = SimpleDirectoryReader("docs").load_data()

# Setup ChromaDB
chroma_client = chromadb.PersistentClient(path="./storage")
chroma_collection = chroma_client.get_or_create_collection("cyb_notes")

# Setup embedding model (free, runs locally)
embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

# Build vector store
vector_store = ChromaVectorStore(chroma_collection=chroma_collection)
storage_context = StorageContext.from_defaults(vector_store=vector_store)

# Index documents
index = VectorStoreIndex.from_documents(
    documents,
    storage_context=storage_context,
    embed_model=embed_model
)

print(f"✅ Ingested {len(documents)} documents into ChromaDB!")