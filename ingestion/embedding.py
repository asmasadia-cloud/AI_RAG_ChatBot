
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_community.document_loaders import PyPDFLoader
# from langchain_text_splitters import RecursiveCharacterTextSplitter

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

# vector = embeddings.embed_query(chunks[0].page_content)

# print(type(vector))
# print(len(vector))
# print(vector[:10])



from langchain_huggingface import HuggingFaceEmbeddings
from config import EMBEDDING_MODEL


def get_embedding_model():
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )
    return embeddings