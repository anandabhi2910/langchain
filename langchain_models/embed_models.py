from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

documents = [
    "Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God of Cricket', holds many batting records.",
    "Rohit Sharma is known for his elegant batting and record-breaking double centuries.",
    "Jasprit Bumrah is an Indian fast bowler known for his unorthodox action and yorkers."
]

query = "tell me about virat kohli"

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2")

doc_embed = embeddings.embed_documents(documents)
query_embed = embeddings.embed_query(query)

ans = cosine_similarity([query_embed],doc_embed)
scores = ans[0]
print(documents[np.argmax(ans)])
print("similarity:", round(float(scores[np.argmax(scores)]),3))
