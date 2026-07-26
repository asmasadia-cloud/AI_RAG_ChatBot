from ingestion.loader import load_pdf
from ingestion.split import split_documents
from ingestion.embedding import get_embedding_model
from ingestion.vector_store import connect_to_pinecone, upload_chunks

from config import PDF_PATH


def main():

    print("Loading PDF...")

    documents = load_pdf(PDF_PATH)

    print("Splitting document...")

    chunks = split_documents(documents)

    print("Loading embedding model...")

    embeddings = get_embedding_model()

    print("Connecting to Pinecone...")

    index = connect_to_pinecone()

    print("Uploading vectors...")

    upload_chunks(index, embeddings, chunks)

    print("Indexing completed successfully!")


if __name__ == "__main__":
    main()