from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from pymongo import MongoClient
from langchain_mongodb import MongoDBAtlasVectorSearch


mongo_uri = "mongodb+sr...."
client = MongoClient(mongo_uri)

api_key = "sk-proj...."

db = client["LDRPRag"]
collection = db["textDoc"]
embeddings = OpenAIEmbeddings(api_key=api_key)

vector_store = MongoDBAtlasVectorSearch(
    collection = collection,
    embedding = embeddings,
    index_name = "ldrp_index"
)

query = "Jack is in which jungle?"

ans = vector_store.similarity_search(query = query, k=3)
print(ans)
context = "".join(doc.page_content for doc in ans)

print("context", context)

prompt = f"""answer based on followinh context only.
if answer is not found in the context say you don't know.
Context:{context}
Question:{query}
"""

llm = ChatOpenAI(model = "gpt-4.1-mini")
response = llm.invoke(prompt)
print("Answer", response.content)