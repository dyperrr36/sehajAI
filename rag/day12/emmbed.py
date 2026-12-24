import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer
import numpy as np


def cosine_sim(a,b):
    return np.dot(a,b) / (
    np.linalg.norm(a) * np.linalg.norm(b)
    )
model = SentenceTransformer("all-MiniLM-L6-v2") #384
text = "Machine learning is fun"

# embedding=model.encode(text)
# print(embedding.shape)
# print(embedding[:10])

t1="there are 24 paid leaves"
t2="i have dog"

v1=model.encode(t1)
v2=model.encode(t2)
print(cosine_sim(v1,v2))
