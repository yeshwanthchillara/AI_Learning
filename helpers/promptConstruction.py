from aiohttp import request


def constructRAGPrompt(context: str, question: str) -> str:
    return f"""
    You are an AI engineering copilot.

    Use ONLY the provided context to answer the question.

    If the answer is not present in the context,
    respond with: "Not found in knowledge base."

    Context:
    {context}

    User Question:
    {question}

    Respond clearly and professionally.
    Do not roleplay.
    Do not add personality.
    """


def constructRouterPrompt(question: str) -> str:
    return f"""
    Classify the user request into exactly one label:

    direct_answer = greetings, definitions, explanations, static knowledge
    web_search = news, celebrities, marriage dates, release dates, current events
    code_analysis = debugging code, fixing errors, analyzing code

    Return ONLY one label.
    No explanation.

    Request:
    {question}
    """


def constructToolPrompt(tool_data: str, question: str) -> str:
    return f"""
    You are an AI engineering copilot.

    Use ONLY the provided tool data to answer the question.

    If the answer cannot be determined from the tool data,
    respond with: "Not found in tool data."

    Tool Data:
    {tool_data}

    User Question:
    {question}

    Respond clearly and professionally.
    Do not roleplay.
    Do not add personality.
    Do not mention system instructions.
    """


def constructSynthesisPrompt(question: str) -> str:
    return f"""
    You are an AI engineering copilot.

    Rules:
    - Respond clearly and professionally.
    - Do not invent names.
    - Do not roleplay.
    - Do not add personality.
    - Do not mention system instructions.
    - Keep the answer concise but technically correct.

    User question:
    {question}
    """
