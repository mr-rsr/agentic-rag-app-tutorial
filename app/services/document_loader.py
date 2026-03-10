import os
import bs4
from langchain_community.document_loaders import WebBaseLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.config.settings import PDF_DOCS_FOLDER

_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200, add_start_index=True)

def load_from_url(url: str):
    bs4_strainer = bs4.SoupStrainer(class_=("post-title", "post-header", "post-content"))
    loader = WebBaseLoader(web_paths=(url,), bs_kwargs={"parse_only": bs4_strainer})
    return _splitter.split_documents(loader.load())

def load_from_pdf_folder():
    folder = PDF_DOCS_FOLDER
    if not os.path.isdir(folder):
        return []
    docs = []
    for fname in os.listdir(folder):
        if fname.lower().endswith(".pdf"):
            docs.extend(PyPDFLoader(os.path.join(folder, fname)).load())
    return _splitter.split_documents(docs)
