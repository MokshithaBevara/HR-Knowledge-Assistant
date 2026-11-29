from src.retriever import retrieve_documents
from src.config import LLM_MODEL
import json

def generate_answer(question, client, chat_history=None):

    # Step 1: Prepare conversation history
    history = ""

    if chat_history:
        for message in chat_history[-6:]:
            history += f"{message['role']}: {message['content']}\n"

    # Step 2: Rewrite follow-up question
    rewrite_prompt = f"""
    Rewrite the latest user question as a clear, standalone question
    using the conversation history.

    Instructions:
    1. Resolve references such as "they", "them", "it", "that",
       "those", and "the limit" using conversation history.
    2. Preserve the exact policy or subject discussed previously.
    3. Prefer the exact terminology used in the HR handbook.
    4. Expand abbreviated or informal policy names when their meaning
       is clear from the conversation.
    5. Example:
       Previous question: How many earned leaves are provided per year?
       Latest question: Can they be carried forward?
       Rewritten question: Can Earned / Privilege Leave (PL)
       be carried forward?
    6. Do not confuse Earned Leave with Casual Leave or other leave types.
    7. Do not introduce new facts or change the user's intent.
    8. If the question is already standalone, keep its meaning unchanged.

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
        # Step 5: Generate answer with relevant source selection
    prompt = f"""
    You are an HR assistant.

    Answer using ONLY the information in the HR handbook context.

    Rules:
    1. Only use information that directly answers the question.
    2. Do not make assumptions or combine unrelated information.
    3. If the answer is unavailable, use exactly:
       I couldn't find that information in the HR handbook.
    4. Select ONLY the sections that directly support your answer.
    5. Do not include unrelated sections as sources.
    6. Source names must exactly match the section names provided.
    7. Return valid JSON in this format:

    {{
        "answer": "Your concise answer",
        "sources": ["Exact section name"]
    }}

    HR Handbook Context:
    {context}

    User Question:
    {standalone_question}
    """

    response = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    # Step 6: Parse response
    try:
        result = json.loads(
            response.choices[0].message.content.strip()
        )

        answer = result["answer"].strip()
        selected_sources = result.get("sources", [])

    except (json.JSONDecodeError, KeyError, TypeError):
        raise RuntimeError(
            "Unable to process the HR assistant response."
        )

    if answer == "I couldn't find that information in the HR handbook.":
        return answer

    # Step 7: Validate and display sources
    available_sources = {
        doc["section"] for doc in documents
    }

    sources = list(dict.fromkeys(
        source for source in selected_sources
        if source in available_sources
    ))

    if not sources:
        sources = [documents[0]["section"]]

    source_text = "\n\n**Sources:** " + ", ".join(sources)

    return answer + source_text

    # Step 6: Check whether the answer was found
    if "I couldn't find that information in the HR handbook." in answer:
        return "I couldn't find that information in the HR handbook."

    # Step 7: Add source references
    sources = list(dict.fromkeys(
        doc["section"] for doc in documents
    ))

    source_text = "\n\n**Sources:** " + ", ".join(sources)

    return answer + source_text