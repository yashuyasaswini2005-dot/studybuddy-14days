
import streamlit as st

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from studybuddy.chat import chat, SYSTEM_PROMPT
from studybuddy.chains import study_chain, make_flashcards


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy AI")
st.caption("Your friendly AI-powered study assistant!")


# --------------------------------
# INITIALIZE CHAT HISTORY
# --------------------------------

if "history" not in st.session_state:
    st.session_state.history = [
        SystemMessage(content=SYSTEM_PROMPT)
    ]


# --------------------------------
# SIDEBAR - STUDY TOOLS
# --------------------------------

st.sidebar.title("📚 Study Tools")

topic = st.sidebar.text_input(
    "Enter your study topic",
    placeholder="Example: Machine Learning"
)


# --------------------------------
# EXPLAIN TOPIC
# --------------------------------

if st.sidebar.button("📖 Explain", use_container_width=True):

    if topic.strip():

        try:
            with st.spinner("Preparing your explanation..."):

                result = study_chain.invoke({
                    "topic": topic.strip(),
                    "level": "college"
                })

            st.session_state.explanation = result

        except Exception as e:
            st.error(f"Explanation error: {e}")

    else:
        st.sidebar.warning("Please enter a topic first.")


# DISPLAY EXPLANATION

if "explanation" in st.session_state:

    st.subheader("📖 Topic Explanation")
    st.write(st.session_state.explanation)


# --------------------------------
# GENERATE FLASHCARDS
# --------------------------------

if st.sidebar.button("🧠 Flashcards", use_container_width=True):

    if topic.strip():

        try:
            with st.spinner("Creating your flashcards..."):

                result = make_flashcards(topic.strip())

            # Handle structured flashcard output
            if hasattr(result, "flashcards"):
                cards = result.flashcards

            elif isinstance(result, dict):
                cards = result.get("flashcards", [])

            else:
                cards = []

            if not cards:
                st.error(
                    "No structured flashcards were returned. "
                    "Check your chains.py and schemas.py files."
                )
            else:
                st.session_state.flashcards = cards

        except Exception as e:
            st.error(f"Flashcards error: {e}")

    else:
        st.sidebar.warning("Please enter a topic first.")


# DISPLAY FLASHCARDS

if "flashcards" in st.session_state:

    st.subheader("🧠 Your Flashcards")

    for i, card in enumerate(st.session_state.flashcards, start=1):

        with st.expander(f"Flashcard {i}"):

            if isinstance(card, dict):
                front = card.get("front", "")
                back = card.get("back", "")
            else:
                front = card.front
                back = card.back

            st.markdown(f"**Question:** {front}")
            st.markdown(f"**Answer:** {back}")


# --------------------------------
# CHAT WITH STUDYBUDDY
# --------------------------------

st.divider()

st.subheader("💬 Chat with StudyBuddy")


# DISPLAY CHAT HISTORY

for message in st.session_state.history[1:]:

    if isinstance(message, HumanMessage):
        role = "user"

    elif isinstance(message, AIMessage):
        role = "assistant"

    else:
        continue

    with st.chat_message(role):
        st.write(message.content)


# CHAT INPUT

user_text = st.chat_input("Ask StudyBuddy anything...")


if user_text:

    with st.chat_message("user"):
        st.write(user_text)

    try:

        with st.spinner("StudyBuddy is thinking..."):

            reply, updated_history = chat(
                st.session_state.history,
                user_text
            )

        st.session_state.history = updated_history

        with st.chat_message("assistant"):
            st.write(reply)

    except Exception as e:
        st.error(f"Chat error: {e}")

    st.rerun()
