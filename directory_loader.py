from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='docs',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)
docs = loader.load()  # Use load() instead of lazy_load()
# print(docs.page_content)
print(docs[0].metadata)

