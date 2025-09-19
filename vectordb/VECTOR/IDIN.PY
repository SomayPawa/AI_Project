from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.schema import Document
from dotenv import load_dotenv

load_dotenv()

# Define documents and custom IDs
docs = [
    Document(
        page_content="Virat Kohli is a Batsman from India who plays for RCB in the IPL.",
        metadata={'team': 'RCB'}
    ),
    Document(
        page_content="MS Dhoni is a Wicket-Keeper from India who plays for CSK in the IPL.",
        metadata={'team': 'CSK'}
    ),
    Document(
        page_content="Jasprit Bumrah is a Bowler from India who plays for MI in the IPL.",
        metadata={"team": "MI"}
    ),
    Document(
        page_content="Somay Lal Pawa is a Batsman from India who plays for RCB in the IPL.",
        metadata={'team': 'RCB'}
    )
]
ids = ["virat", "dhoni", "bumrah", "somay"]

vector_store = Chroma(
    embedding_function=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2"),
    persist_directory='chroma_db',
    collection_name='sample'
)

# Add documents with custom IDs
result = vector_store.add_documents(docs, ids=ids)

# Similarity search
similar_ans = vector_store.similarity_search(
    query='who among these are a bowler?',
    k=2
)

# Similarity search with score and filter
similarity_Sc = vector_store.similarity_search_with_score(
    query='who among these are a batsman',
    filter={"team": "RCB"},
    k=2
)

print("similarity search:")
for doc in similar_ans:
    print(doc)
print()

print("similarity score:")
for doc, score in similarity_Sc:
    print(f"Document: {doc}\nScore: {score}\n")

### update the doc

updated_doc1 = Document(
    page_content='Virat Kohli is the former captain of RCB',
    metadata={'team': 'RCB'}
)
vector_store.update_document(document_id='virat', document=updated_doc1)

### delete the doc
vector_store.delete(ids=['virat'])

### show all the doc
total_doc = vector_store.get(include=['embeddings', 'documents', 'metadatas'])
# print("All documents after update and delete:")
print(total_doc)