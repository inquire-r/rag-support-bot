print(">>> retriever.py loaded (NEW OpenAI client) <<<")
from openai import OpenAI
import os
client = OpenAI()

class Retriever:
    def __init__(self, embedder, vector_store, top_k=5):
        self.embedder = embedder
        self.vector_store = vector_store
        self.top_k = top_k

    def retrieve(self, query):
        query_vec = self.embedder.model.encode(query)
        return self.vector_store.search(query_vec, self.top_k)

class AnswerGenerator:
    def __init__(self, model="gpt-4o-mini"):
        self.model = model

    def generate_answer(self, question, chunks):
        context = "\n\n".join(
            f"Source ({c['parent_url']}):\n{c['chunk_text']}" for c in chunks
        )
        prompt = f"""Answer ONLY from the context below.
If not found, say "I don't know".

Context:
{context}

Question:
{question}
""" 

        response = client.chat.completions.create(
            model=self.model,
            messages=[
               {"role": "system", "content": "You are a helpful support assistant."},
               {"role": "user", "content": prompt}
               ],
            temperature=0
        )   

        return {
            "answer":  response.choices[0].message.content,
            "sources": list({c["parent_url"] for c in chunks})
        }


print(">>> retriever.py initialized (NEW OpenAI client) <<<")