from langchain_community.document_loaders import TextLoader
loader = TextLoader('Poem.txt',encoding='utf-8');


docs = loader.load()

print("the page content is ",docs[0].page_content);
print(docs[0].metadata);