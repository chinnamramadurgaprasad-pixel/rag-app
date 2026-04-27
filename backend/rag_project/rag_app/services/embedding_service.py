# import os
# from google import genai

# client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

# def get_embedding(text):
#     response = client.models.embed_content(
#         model="text-embedding-004",   # ✅ correct model
#         contents=[text]               # ✅ MUST be list
#     )

#     return response.embeddings[0].values


from sentence_transformers import SentenceTransformer

# Load once (fast after first time)
model = SentenceTransformer('all-MiniLM-L6-v2')

def get_embedding(text):
    return model.encode(text).tolist()