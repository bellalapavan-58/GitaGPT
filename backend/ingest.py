print("INGEST SCRIPT STARTED")

from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load Gita text
with open("../data/gita.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Split text into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = splitter.split_text(text)

print(f"Total chunks created: {len(chunks)}")

# Create embeddings
embeddings = OpenAIEmbeddings()

# Create FAISS index
db = FAISS.from_texts(chunks, embeddings)

# Save index
db.save_local("../embeddings/faiss_index")

print("FAISS index created and saved successfully.")
