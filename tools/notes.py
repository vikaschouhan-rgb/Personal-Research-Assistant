from hitl.approval import ask_approval
from memory.vector_store import add_fact


def save_note(note):

    approved = ask_approval(note)

    if approved:

        add_fact(note)

        return "Note saved"

    return "Note rejected"