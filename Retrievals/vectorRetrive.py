from langchain_community.vectorstores import Chroma;
from langchain_huggingface import HuggingFaceEmbeddings;
from langchain_core.documents import Document;
from dotenv import load_dotenv;

load_dotenv()

documents = [
    Document(page_content="Langchain helps developer build llm application easily"),
    Document(page_content="chroma is a vector database optimized for LLM-based Search"),
    Document(page_content="Embedding convert text into high-dimensional vectors"),
    Document(page_content="Hugging face provide Powerful embedding models"),
    Document(page_content="Hugging face provide Powerful embedding models")
]

embedding_model=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=embedding_model,
    collection_name="my_collection"
)

retriver = vectorstore.as_retriever(search_type = "mmr",search_kwargs = {"k":2,"lambda_mult":0.5})

query = "what is hugging face"
results = retriver.invoke(query);

for i,doc in enumerate(results):
    print(f"\n Result {i+1} ----")
    print(doc.page_content);
