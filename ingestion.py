from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import CharacterTextSplitter
import os

class PDFIngestionpipeline:
    
    def __init__(self, pdf_folder, chunk_size=500, chunk_overlap=50):
        self.pdf_folder = pdf_folder
        self.splitter = CharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separator="\n"
        )
    
    def process_pdf(self,pdf_path):
        loader = PyPDFLoader(pdf_path)
        docs = loader.load()  # gives document 
        split_docs = self.splitter.split_documents(docs)
        return split_docs

    def run(self): # run pipeline
        documents = []
        for file in os.listdir(self.pdf_folder):
            if file.endswith(".pdf"):
                full_path = os.path.join(self.pdf_folder, file)
                print(f"Processing: {full_path}")
                documents.extend(self.process_pdf(full_path))
        return documents