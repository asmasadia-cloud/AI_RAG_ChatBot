from langchain_community.document_loaders import PyPDFLoader


loader = PyPDFLoader("DataContext/Papers/AgenticRAG.pdf")

def load_pdf(pdf_path):
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    return documents
