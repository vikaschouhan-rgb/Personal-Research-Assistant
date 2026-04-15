from ddgs import DDGS

from observability.logger import log_event


def search_web(query):

    log_event("TOOL_CALL", "web_search")

    try:

        results = []

        with DDGS() as ddgs:

            for r in ddgs.text(
                query,
                max_results=3
            ):

                results.append(
                    {
                        "title": r.get("title"),
                        "link": r.get("href"),
                        "snippet": r.get("body")
                    }
                )

        if not results:

            return "No results found."

        return results

    except Exception as e:

        return f"Web search error: {str(e)}"