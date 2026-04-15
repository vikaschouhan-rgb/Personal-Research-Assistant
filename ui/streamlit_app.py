# from memory import *
import streamlit as st

import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from agent.research_agent import run_agent

# st.title(
#     "Personal Research Assistant"
# )

# # if st.button("Clear Chat"):

# #     st.session_state.messages = []

# #     memory.messages = []

# #     memory.save()

# #     st.rerun()
    
# query = st.text_input(
#     "Ask something"
# )

# # if st.button("Submit"):

# #     response = run_agent(query)

# #     st.write(response)

# if st.button("Submit"):

#     placeholder = st.empty()

#     text = ""

#     for chunk in run_agent(query):

#         text += chunk

#         placeholder.write(text)
    

from agent.research_agent import run_agent
from memory.short_term import ShortTermMemory


st.set_page_config(
    page_title="Personal Research Assistant",
    layout="centered"
)

if st.button("Clear Chat"):

    import os

    if os.path.exists("chat_history.json"):
        os.remove("chat_history.json")

    st.rerun()

st.title("Personal Research Assistant")


memory = ShortTermMemory()


# Always load latest messages
messages = memory.get_messages()


# Display chat history
for msg in messages:

    with st.chat_message(msg["role"]):

        st.write(msg["content"])


# User input
prompt = st.chat_input(
    "Ask something..."
)


if prompt:

    with st.chat_message("user"):
        st.write(prompt)

    # streaming response
    with st.chat_message("assistant"):

        placeholder = st.empty()

        full_response = ""

        result = run_agent(prompt)

        # If streaming
        if hasattr(result, "__iter__"):

            for chunk in result:

                full_response += chunk

                placeholder.markdown(full_response)

        else:

            full_response = result

            placeholder.markdown(full_response)

    st.rerun()