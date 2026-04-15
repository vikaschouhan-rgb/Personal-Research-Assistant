def route(query):

    q = query.lower()

    if "save" in q or "note" in q:
        return "save_note"

    if "date" in q or "today" in q:
        return "calendar"

    if "search" in q:
        return "web_search"

    # default → LLM

    return "llm"