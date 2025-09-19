from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader = DirectoryLoader(
    path = 'Books',
    glob = '*.pdf',
    loader_cls=PyPDFLoader
)

docs1 = loader.load();

docs2 = loader.lazy_load();

print(docs1);

for document in docs2:
    print(document);