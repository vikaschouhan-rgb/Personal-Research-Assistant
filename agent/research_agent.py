# from agent.router import route
# from agent.llm import generate, generate_stream

# from tools.web_search import search_web
# from tools.notes import save_note
# from tools.calendar import get_today

# from memory.short_term import ShortTermMemory

# from observability.logger import log_event


# memory = ShortTermMemory()


# def run_agent(query):

#     log_event("USER_QUERY", query)

#     memory.add("user", query)

#     tool = route(query)

#     log_event("ROUTER_DECISION", tool)

#     if tool == "web_search":

#         result = search_web(query)

#     elif tool == "save_note":

#         result = save_note(query)

#     elif tool == "calendar":

#         result = get_today()

#     else:

#         return generate_stream(query)

#     memory.add("assistant", result)

#     return result


from agent.router import route
from agent.llm import generate_stream, generate

from tools.web_search import search_web
from tools.notes import save_note
from tools.calendar import get_today

from memory.short_term import ShortTermMemory
from observability.logger import log_event


memory = ShortTermMemory()


def run_agent(query):

    log_event("USER_QUERY", query)

    memory.add("user", query)

    tool = route(query)

    log_event("ROUTER_DECISION", tool)

    # Non-streaming tools
    if tool == "web_search":

        result = search_web(query)

        memory.add("assistant", result)

        return result

    if tool == "save_note":

        result = save_note(query)

        memory.add("assistant", result)

        return result

    if tool == "calendar":

        result = get_today()

        memory.add("assistant", result)

        return result

    # Streaming LLM response
    full_response = ""

    for chunk in generate_stream(query):

        full_response += chunk

        yield chunk

    memory.add("assistant", full_response)