def rule_based_router(question: str) -> str:
    q = question.lower()

    # Strong web indicators
    if any(word in q for word in [
        "latest",
        "today",
        "news",
        "marry",
        "marriage",
        "release date",
        "current",
        "recent",
        "version",
        "celebrity",
    ]):
        return "web_search"

    # Code indicators
    if any(word in q for word in [
        "error",
        "bug",
        "fix",
        "debug",
        "exception",
        "stack trace",
        "why is my",
        "code",
        "not rendering"
    ]):
        return "code_analysis"

    return None