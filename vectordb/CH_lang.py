from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from sentence_transformers import SentenceTransformer

from langchain.schema import Document
from dotenv import load_dotenv

load_dotenv()

doc1 = Document(
    page_content="Virat Kohli is a Batsman from India who plays for RCB in the IPL.",
    metadata = {'team': 'RCB'}
)
doc2 = Document(
    page_content="MS Dhoni is a Wicket-Keeper from India who plays for CSK in the IPL.",
    metadata = {'team': 'CSK'}
)
doc3 = Document(
    page_content="Jasprit Bumrah is a Bowler from India who plays for MI in the IPL.",
    metadata={"team": "MI"}
)
doc4 = Document(
    page_content="Somay Lal Pawa is a Batsman from India who plays for RCB in the IPL.",
    metadata = {'team': 'RCB'}
)

docs = [doc1,doc2,doc3,doc4]

vector_store = Chroma(
    # embedding_function= SentenceTransformer(),
    embedding_function=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2"),
    persist_directory='chroma_db', # location 
    collection_name='sample' # collection name 
)

result = vector_store.add_documents(docs)
# print(result);

total_doc = vector_store.get(include=['embeddings','documents','metadatas']);
# print(total_doc);


## search the element 
similar_ans = vector_store.similarity_search(
    query='who among these are a blower? ',
    k = 2 # top k answer
)

### similarity score

similarity_Sc = vector_store.similarity_search_with_score(
    query='who among these are a batsman',
    filter={"team":"RCB"},
    k = 2
)

print("similarity search:")
for doc in similar_ans:
    print(doc)
print()

print("similarity score:")
for doc, score in similarity_Sc:
    print(f"Document: {doc}\nScore: {score}\n")
    
    
## how to update the doc

updated_doc1 = Document(
    page_content='Virat kholi is the former captain of RCB',
    metadata = {'team': 'RCB'}
)


vector_store.update_document(document_id='a64caf5f-4b23-4986-84f6-1d3f5b6a1cb5',document=updated_doc1);

total_doc = vector_store.get(include=['embeddings','documents','metadatas']);
# print(total_doc);


vector_store.delete(ids = ['a64caf5f-4b23-4986-84f6-1d3f5b6a1cb5'])


total_doc = vector_store.get(include=['embeddings','documents','metadatas']);
print(total_doc);



















