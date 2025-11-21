import pandas as pd
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

# Model
model = SentenceTransformer("all-MiniLM-L6-v2")

# FAQ Data
data = pd.DataFrame({
    'question': [
        'How do I reset my password?',
        'Where can I find the user manual?',
        'How to contact support?',
        'How do I update the software?'
    ],
    'answer': [
        'Go to settings and click reset password.',
        'The user manual is available on the product page.',
        'Contact us at support@example.com.',
        'Visit settings > update to install latest software.'
    ]
})

# Embeddings (IMPORTANT: convert to float32)
faq_embeddings = model.encode(data['question'].tolist()).astype('float32')

# Build FAISS index
index = faiss.IndexFlatL2(faq_embeddings.shape[1])
index.add(faq_embeddings)

# Search function
def search_faq(query):
    query_emb = model.encode([query]).astype('float32')
    D, I = index.search(query_emb, k=1)
    return data.iloc[I[0][0]].answer