from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('Somay_lal_cv.pdf');

docs = loader.load();

print(docs);
print(len(docs));