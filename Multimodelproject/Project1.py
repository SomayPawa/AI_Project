# start with pdf
from langchain_community.document_loaders import PyPDFLoader;
from langchain_huggingface import HuggingFaceEmbeddings;
from langchain_community.vectorstores import Chroma;

from dotenv import load_dotenv;

load_dotenv()

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
