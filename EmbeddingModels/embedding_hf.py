from langchain.embeddings import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
text = "Delhi is the capital of India"
query_result = embeddings.embed_query(text)
print(str(query_result))