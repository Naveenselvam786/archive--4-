import pandas as pd
import faiss
from sentence_transformers import SentenceTransformer

# Load dataset
df = pd.read_csv("AI.csv", encoding="latin1")

# Remove empty rows
df = df.dropna()

# Combine Question and Answer
documents = (df["Question"] + " " + df["Answer"]).tolist()

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Using all-MiniLM-L6-v2 model which generates embeddings of 384 dimensions
# Embedding dimensions represent how text is converted into numerical vectors
# Higher dimensions capture richer semantic meaning but increase computation cost

# Get embedding dimension
embedding_dimension = model.get_sentence_embedding_dimension()
print("Embedding Dimension:", embedding_dimension)

# Convert documents to embeddings
doc_embeddings = model.encode(documents)

# Store in FAISS
index = faiss.IndexFlatL2(doc_embeddings.shape[1])
index.add(doc_embeddings)

# User query
query = input("Enter your query: ")

query_embedding = model.encode([query])

# Search result
D, I = index.search(query_embedding, k=1)

# Show output
print("\nMost Relevant Result:\n")
print(documents[I[0][0]])