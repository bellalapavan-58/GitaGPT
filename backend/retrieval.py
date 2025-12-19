from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

# Load embeddings model
embeddings = OpenAIEmbeddings()

# Load FAISS index (already created)
db = FAISS.load_local(
    "../embeddings/faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

def retrieve_context(question: str, k: int = 3) -> str:
    """
    Retrieve top-k relevant Bhagavad Gita chunks for a given question.
    """
    docs = db.similarity_search(question, k=k)

    context = "\n\n".join(doc.page_content for doc in docs)
    return context
