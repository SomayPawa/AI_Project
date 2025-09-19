from langchain_openai import OpenAIEmbeddings;
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity;
import numpy as np;

load_dotenv();

embedding = OpenAIEmbeddings(model='text-embedding-3-large',dimensions=300);

documents = [
    "Virat Kohli is known as the Chase Master for his incredible consistency in run chases across formats. He has been one of India most reliable batsmen in ODI cricket.",
    "MS Dhoni, the former Indian captain, is celebrated for his calmness under pressure and his iconic finishing ability, especially with the helicopter shot.",
    "Sachin Tendulkar, often called the God of Cricket, holds the record for 100 international centuries and inspired generations of cricketers worldwide.",
    "Rohit Sharma, nicknamed the Hitman, is famous for his elegant stroke play and for scoring three double centuries in ODI cricket.",
    "Jasprit Bumrah is regarded as one of the best fast bowlers in modern cricket, known for his deadly yorkers and ability to bowl in the death overs."
]
query = "tell me about virat kohli"

doc_emb = embedding.embed_documents(documents);
query_emb = embedding.embed_query(query);

scores = cosine_similarity([query_emb],doc_emb)[0];
index,score = sorted(list(enumerate(scores)),key=lambda x : x[1])[-1];

# index, score = sorted(list(enumerate(scores)), key=lambda x: x[1], reverse=True)[0]

print(query);
print(documents[index]);

print("the score is ",score);






