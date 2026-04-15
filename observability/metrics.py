metrics = {
    "llm_calls": 0,
    "tool_calls": 0
}


def increment(metric):

    metrics[metric] += 1


def get_metrics():

    return metrics