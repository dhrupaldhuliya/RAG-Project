from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from pymongo import MongoClient

# OpenAI API Key
api_key = "sk-pro...."

# MongoDB Connection

mongo_uri = "mongodb+.."
# Load text file
loader = TextLoader("example.txt", encoding="utf-8")
documents = loader.load()

# Split documents
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

docs = text_splitter.split_documents(documents)

# Generate embeddings
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=api_key
)

# Connect to MongoDB
client = MongoClient(mongo_uri)

db = client["LDRPRag"]
collection = db["textDoc"]

# Insert documents into MongoDB
for doc in docs:

    embedding = embeddings.embed_query(doc.page_content)

    document_data = {
        "text": doc.page_content,
        "embedding": embedding
    }

    collection.insert_one(document_data)

print("Documents ingested and stored in MongoDB!")

client.close()
