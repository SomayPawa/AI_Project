from langchain_community.document_loaders import WebBaseLoader

# Use a public URL for reliable results
url = 'https://www.google.com'

loader = WebBaseLoader(url)

docs = loader.load()

for doc in docs:
    print("Page content:", doc.page_content)
    print("Metadata:", doc.metadata)