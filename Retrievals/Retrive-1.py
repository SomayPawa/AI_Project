from langchain_community.retrievers import WikipediaRetriever

query = "tell me all about ind vs pak asia cup"

retriever = WikipediaRetriever(top_k_results=2,lang="en");

docs = retriever.invoke(query);

for i , doc in enumerate(docs):
    print(f"result {i+1} ----")
    print(f"content {doc.page_content} --> ");
    