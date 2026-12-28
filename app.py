
import streamlit as st
from pathlib import Path

from studybuddy.documents import load_all
from studybuddy.chains import (
    summarise_chain,
    map_reduce_summarise_chain,
    make_flashcards,
    make_quiz
)


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)


# =====================================
# PROFESSIONAL DESIGN
# =====================================

st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.dashboard-title {
    font-size: 36px;
    font-weight: 800;
    color: #2446a8;
}

.dashboard-subtitle {
    color: #64748b;
    font-size: 16px;
}

div.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
}

div.stDownloadButton > button {
    border-radius: 10px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# =====================================
# SESSION STATE
# =====================================

defaults = {
    "documents": [],
    "notes_text": "",
    "summary": "",
    "flashcards": [],
    "flashcard_index": 0,
    "quiz_questions": [],
    "quiz_index": 0,
    "quiz_answers": {},
    "quiz_completed": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =====================================
# PROJECT FOLDER
# =====================================

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)


# =====================================
# HEADER
# =====================================

st.markdown(
    '<div class="dashboard-title">📚 StudyBuddy AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="dashboard-subtitle">'
    'Your personal AI-powered learning assistant'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("📚 StudyBuddy")
st.sidebar.caption("Your Learning Dashboard")

st.sidebar.subheader("📄 Upload Your Notes")

uploaded_files = st.sidebar.file_uploader(
    "Choose PDF or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

if st.sidebar.button("Save Uploaded Files", use_container_width=True):

    if uploaded_files:

        for uploaded_file in uploaded_files:

            file_path = DATA_DIR / Path(uploaded_file.name).name

            with open(file_path, "wb") as file:
                file.write(uploaded_file.getbuffer())

        st.sidebar.success("Files saved successfully!")

    else:
        st.sidebar.warning("Please select files first.")


if st.sidebar.button("Load My Notes", use_container_width=True):

    try:
        with st.spinner("Loading your notes..."):

            documents = load_all(str(DATA_DIR))

        if documents:

            st.session_state.documents = documents

            st.session_state.notes_text = "\n".join(
                doc.page_content for doc in documents
            )

            # Reset generated content when new notes are loaded
            st.session_state.summary = ""
            st.session_state.flashcards = []
            st.session_state.quiz_questions = []
            st.session_state.quiz_answers = {}
            st.session_state.quiz_index = 0
            st.session_state.quiz_completed = False

            st.sidebar.success(
                f"{len(documents)} document(s) loaded!"
            )

        else:
            st.sidebar.warning("No PDF or TXT files found.")

    except Exception as e:
        st.sidebar.error(f"Loading error: {e}")


st.sidebar.divider()

st.sidebar.info(
    "Upload your notes, generate summaries, "
    "study flashcards and test your knowledge!"
)


# =====================================
# DASHBOARD STATUS
# =====================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Documents Loaded",
        len(st.session_state.documents)
    )

with col2:
    st.metric(
        "Flashcards",
        len(st.session_state.flashcards)
    )

with col3:
    st.metric(
        "Quiz Questions",
        len(st.session_state.quiz_questions)
    )


st.divider()


# =====================================
# CHECK DOCUMENTS
# =====================================

if not st.session_state.documents:

    st.info(
        "👈 Upload your PDF/TXT notes and click "
        "'Load My Notes' in the sidebar to get started."
    )

else:

    # =================================
    # SUMMARY SECTION
    # =================================

    st.header("📚 1. Document Summarizer")

    summary_method = st.selectbox(
        "Choose Summary Method",
        ["Stuff", "Map-Reduce"]
    )

    if st.button("Generate Summary", type="primary"):

        try:
            with st.spinner("Generating summary..."):

                if summary_method == "Stuff":

                    result = summarise_chain.invoke({
                        "input_documents": st.session_state.documents
                    })

                else:

                    result = map_reduce_summarise_chain.invoke({
                        "input_documents": st.session_state.documents
                    })

                st.session_state.summary = result["output_text"]

            st.success("Summary generated successfully!")

        except Exception as e:
            st.error(f"Summary error: {e}")


    if st.session_state.summary:

        st.subheader("📝 Summary of Your Notes")

        st.write(st.session_state.summary)

        st.download_button(
            "⬇️ Download Summary as TXT",
            data=st.session_state.summary,
            file_name="StudyBuddy_Summary.txt",
            mime="text/plain"
        )


    st.divider()


    # =================================
    # FLASHCARD SECTION
    # =================================

    st.header("🃏 2. Flashcard Learning")

    st.write("Generate five flashcards from your notes.")

    if st.button("Generate 5 Flashcards"):

        try:
            with st.spinner("Creating flashcards..."):

                result = make_flashcards(
                    st.session_state.notes_text[:14000]
                )

                if len(result.flashcards) != 5:
                    st.error("The model did not generate exactly five cards.")
                else:
                    st.session_state.flashcards = result.flashcards
                    st.session_state.flashcard_index = 0

                    st.success("Flashcards generated!")

        except Exception as e:
            st.error(f"Flashcard error: {e}")


    if st.session_state.flashcards:

        cards = st.session_state.flashcards
        total_cards = len(cards)
        current = st.session_state.flashcard_index

        st.progress((current + 1) / total_cards)

        st.caption(
            f"Flashcard {current + 1} of {total_cards}"
        )

        card = cards[current]

        with st.container(border=True):

            st.markdown("### ❓ Question")

            st.write(card.front)

            with st.expander("👀 Show Answer"):
                st.markdown("### ✅ Answer")
                st.write(card.back)


        previous_col, next_col = st.columns(2)

        with previous_col:

            if st.button(
                "⬅️ Previous",
                disabled=(current == 0),
                use_container_width=True
            ):
                st.session_state.flashcard_index -= 1
                st.rerun()

        with next_col:

            if st.button(
                "Next ➡️",
                disabled=(current == total_cards - 1),
                use_container_width=True
            ):
                st.session_state.flashcard_index += 1
                st.rerun()


        if current == total_cards - 1:

            st.success("🎉 You have reached the last flashcard!")


    st.divider()


    # =================================
    # QUIZ SECTION
    # =================================

    st.header("📝 3. Knowledge Quiz")

    st.write(
        "Test your knowledge with 10 questions "
        "based on your uploaded notes."
    )


    if st.button("Generate 10 Quiz Questions"):

        try:
            with st.spinner("Preparing your quiz..."):

                result = make_quiz(
                    st.session_state.notes_text[:14000]
                )

                if len(result.questions) != 10:

                    st.error(
                        "The model did not generate exactly 10 questions. "
                        "Please try again."
                    )

                else:

                    st.session_state.quiz_questions = result.questions
                    st.session_state.quiz_index = 0
                    st.session_state.quiz_answers = {}
                    st.session_state.quiz_completed = False

                    st.success("Your 10-question quiz is ready!")

        except Exception as e:
            st.error(f"Quiz error: {e}")


    # =================================
    # QUIZ DISPLAY
    # =================================

    if st.session_state.quiz_questions:

        questions = st.session_state.quiz_questions
        total_questions = len(questions)

        answered_count = len(st.session_state.quiz_answers)

        progress = answered_count / total_questions

        st.subheader("📊 Your Quiz Progress")

        st.progress(progress)

        st.write(
            f"Completed: {answered_count} / {total_questions} questions"
        )


        if answered_count == total_questions:

            score = sum(
                1
                for i, answer in st.session_state.quiz_answers.items()
                if answer == questions[i].correct_index
            )

            st.session_state.quiz_completed = True

            st.balloons()

            st.success("🎉 Quiz completed!")

            st.subheader("🏆 Your Final Result")

            result_col1, result_col2 = st.columns(2)

            with result_col1:
                st.metric(
                    "Your Score",
                    f"{score}/{total_questions}"
                )

            with result_col2:
                st.metric(
                    "Percentage",
                    f"{(score / total_questions) * 100:.0f}%"
                )

            if score >= 8:
                st.success("Excellent work! Keep it up!")

            elif score >= 5:
                st.info("Good effort! Keep practicing.")

            else:
                st.warning("Keep learning. You can improve!")


            st.subheader("📋 Answer Review")

            for i, question in enumerate(questions):

                user_answer = st.session_state.quiz_answers[i]

                with st.expander(f"Question {i + 1}"):

                    st.write(question.question)

                    st.write(
                        "Your answer: "
                        + question.options[user_answer]
                    )

                    st.write(
                        "Correct answer: "
                        + question.options[question.correct_index]
                    )

                    st.write(
                        "Explanation: "
                        + question.explanation
                    )

                    if user_answer == question.correct_index:
                        st.success("Correct")
                    else:
                        st.error("Incorrect")


            if st.button("🔄 Retake Quiz"):

                st.session_state.quiz_answers = {}
                st.session_state.quiz_index = 0
                st.session_state.quiz_completed = False

                st.rerun()


        else:

            current_index = st.session_state.quiz_index

            question = questions[current_index]

            st.subheader(
                f"Question {current_index + 1} of {total_questions}"
            )

            st.write(question.question)

            previous_answer = st.session_state.quiz_answers.get(
                current_index
            )

            if previous_answer is not None:

                default_option = previous_answer

            else:

                default_option = None


            with st.form(
                key=f"quiz_form_{current_index}"
            ):

                selected_option = st.radio(
                    "Choose your answer:",
                    question.options,
                    index=default_option,
                    key=f"quiz_radio_{current_index}"
                )

                submitted = st.form_submit_button(
                    "Submit Answer",
                    use_container_width=True
                )


            if submitted:

                if selected_option is None:

                    st.warning("Please select an answer.")

                else:

                    selected_index = question.options.index(
                        selected_option
                    )

                    st.session_state.quiz_answers[
                        current_index
                    ] = selected_index

                    st.rerun()


            # Show feedback for an answered question

            if current_index in st.session_state.quiz_answers:

                user_answer = st.session_state.quiz_answers[
                    current_index
                ]

                if user_answer == question.correct_index:

                    st.success("✅ Correct answer!")

                else:

                    st.error("❌ Incorrect answer.")

                    st.write(
                        "Correct answer: "
                        + question.options[question.correct_index]
                    )

                st.info(
                    "Explanation: " + question.explanation
                )


            # QUIZ NAVIGATION

            previous_col, next_col = st.columns(2)

            with previous_col:

                if st.button(
                    "⬅️ Previous Question",
                    disabled=(current_index == 0),
                    use_container_width=True
                ):

                    st.session_state.quiz_index -= 1
                    st.rerun()


            with next_col:

                if st.button(
                    "Next Question ➡️",
                    disabled=(
                        current_index == total_questions - 1
                        or current_index not in st.session_state.quiz_answers
                    ),
                    use_container_width=True
                ):

                    st.session_state.quiz_index += 1
                    st.rerun()


            if current_index == total_questions - 1:

                if answered_count == total_questions - 1:

                    st.caption(
                        "Submit your final answer to see your score."
                    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown(
    "<center>📚 <b>StudyBuddy AI</b> | "
    "Learn Smart, Study Better!</center>",
    unsafe_allow_html=True
)
