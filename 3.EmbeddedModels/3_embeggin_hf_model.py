from langchain_huggingface import HuggingFaceEmbeddings

# Load the embeddings model (MiniLM is lightweight & fast)
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

query = "What is the capital of India?"
vector = embedding.embed_query(query)

print("Embedding vector length:", len(vector))
print("First 10 values:", vector[:10])
print("embedding vectors: ",str(vector));
