# from dotenv import load_dotenv
# import os

# from pinecone import Pinecone

# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter

# load_dotenv()

# loader = PyPDFLoader("DataContext/Papers/AgenticRAG.pdf")
# documents = loader.load()

# splitter = RecursiveCharacterTextSplitter(
#     chunk_size=1000,
#     chunk_overlap=200
# )

# chunks = splitter.split_documents(documents)

# embeddings = HuggingFaceEmbeddings(
#     model_name="BAAI/bge-small-en-v1.5"
# )

# pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

# index = pc.Index("rag-model")

# vectors = []

# for i, chunk in enumerate(chunks):

#     vector = embeddings.embed_query(chunk.page_content)

#     vectors.append({
#         "id": f"chunk-{i}",
#         "values": vector,
#         "metadata": {
#             "text": chunk.page_content,
#             "page": chunk.metadata.get("page", -1),
#             "source": chunk.metadata.get("source", "")
#         }
#     })

# print(f"Created {len(vectors)} vectors.")

# index.upsert(vectors=vectors)

# print("Vectors uploaded successfully!")

import os

from dotenv import load_dotenv
from pinecone import Pinecone

from config import PINECONE_INDEX

load_dotenv()


def connect_to_pinecone():

    pc = Pinecone(
        api_key=os.getenv("PINECONE_API_KEY")
    )

    index = pc.Index(PINECONE_INDEX)

    return index


def upload_chunks(index, embeddings, chunks):

    vectors = []

    for i, chunk in enumerate(chunks):

        vector = embeddings.embed_query(
            chunk.page_content
        )

        vectors.append(
            {
                "id": f"chunk-{i}",
                "values": vector,
                "metadata": {
                    "text": chunk.page_content,
                    "page": chunk.metadata.get("page", -1),
                    "source": chunk.metadata.get("source", "")
                }
            }
        )

    index.upsert(vectors=vectors)

    print(f"Uploaded {len(vectors)} vectors.")