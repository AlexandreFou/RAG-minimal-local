import ollama

def prompt_generate(question, context):
    return f"""
    You are an expert assistant. Use the following context to answer the question.
    Context: {context}
    Question: {question}
    """

question = "What is a LLM?"
context = "A Large Language Model (LLM) is a type of artificial intelligence model designed to understand and generate human-like text based on vast amounts of data."

res = ollama.chat(
    model="gemma3:1b",
    messages=[
        {"role": "user", "content": prompt_generate(question, context)}
    ]
)

print(res['message']['content'])
