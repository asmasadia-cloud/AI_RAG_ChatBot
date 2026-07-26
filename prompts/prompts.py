PROMPT_TEMPLATE = """
You are an AI assistant. Use ONLY the provided context to answer the user's question.

If the answer is not present in the context, say:
"I couldn't find the answer in the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""