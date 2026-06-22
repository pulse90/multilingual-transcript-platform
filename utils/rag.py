from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


embedding_model = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

db = None


def create_vector_store(text):

    global db

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_text(text)

    db = FAISS.from_texts(
        chunks,
        embedding_model
    )

    return db


def retrieve(query):

    global db

    if db is None:
        return "No transcript indexed."

    docs = db.similarity_search(
        query,
        k=3
    )

    return "\n".join(
        [d.page_content for d in docs]
    )