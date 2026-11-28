from src.retriever import retrieve_documents
from src.config import LLM_MODEL


def generate_answer(question, client, chat_history=None):

    # Step 1: Prepare conversation history
    history = ""

    if chat_history:
        for message in chat_history[-6:]:
            history += f"{message['role']}: {message['content']}\n"

    # Step 2: Rewrite follow-up question
    rewrite_prompt = f"""
    Convert the latest user question into a clear, standalone question.

    Instructions:
    1. Use conversation history to resolve references such as
       "they", "them", "it", "that", and "the limit".
    2. Preserve the exact meaning and intent of the user's question.
    3. Use simple, direct wording.
    4. Prefer terminology and phrasing used in the HR handbook.
    5. Prefer direct questions such as "Can casual leave be carried forward?"
           instead of unnecessarily rephrasing them.
    6. Avoid adding unnecessary words or changing the meaning.
    7. If the question is already standalone, keep it unchanged.

    Conversation History:
    {history}

    Latest Question:
    {question}

    Return only the rewritten question.
    """

    rewritten = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": rewrite_prompt}],
        temperature=0
    )

    standalone_question = rewritten.choices[0].message.content.strip()

    # Step 3: Retrieve relevant documents
    documents = retrieve_documents(standalone_question)

    if not documents:
        return "I couldn't find that information in the HR handbook."

    # Step 4: Prepare context
    context = "\n\n".join(
        f"Section: {doc['section']}\nContent: {doc['content']}"
        for doc in documents
    )

    # Step 5: Generate answer
    prompt = f"""
    You are an HR assistant.

    Answer using ONLY the information in the HR handbook context.

    Rules:
    1. Only use information that directly answers the question.
    2. Do not make assumptions or combine unrelated information.
    3. If the answer is unavailable, respond exactly:
       I couldn't find that information in the HR handbook.
    4. Do not include section names, source references,
       headings, or citations in your answer.
    5. Provide a clear and concise response.

    HR Handbook Context:
    {context}

    User Question:
    {standalone_question}

    Answer:
    """

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    answer = response.choices[0].message.content.strip()

    # Step 6: Check whether the answer was found
    if "I couldn't find that information in the HR handbook." in answer:
        return "I couldn't find that information in the HR handbook."

    # Step 7: Add source references
    sources = list(dict.fromkeys(
        doc["section"] for doc in documents
    ))

    source_text = "\n\n**Sources:** " + ", ".join(sources)

    return answer + source_text
