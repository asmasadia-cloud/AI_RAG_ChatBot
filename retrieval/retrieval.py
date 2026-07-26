# from dotenv import load_dotenv
# import os

# from pinecone import Pinecone
# from langchain_huggingface import HuggingFaceEmbeddings
# load_dotenv()

# pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

# index = pc.Index("rag-model")

# embeddings = HuggingFaceEmbeddings(
#     model_name="BAAI/bge-small-en-v1.5"
# )

# question = "What is Agentic RAG?"

# query_vector = embeddings.embed_query(question)

# results = index.query(
#     vector=query_vector,
#     top_k=3,
#     include_metadata=True
# )

# print("Top Matching Chunks:\n")

# for match in results["matches"]:
#     print("Score:", match["score"])
#     print("Page:", match["metadata"]["page"])
#     print(match["metadata"]["text"])
#     print("-" * 60)

    

from ingestion.embedding import get_embedding_model
from ingestion.vector_store import connect_to_pinecone

from config import TOP_K


def retrieve(question):

    embeddings = get_embedding_model()

    index = connect_to_pinecone()

    query_vector = embeddings.embed_query(question)

    results = index.query(
        vector=query_vector,
        top_k=TOP_K,
        include_metadata=True
    )

    return results["matches"]