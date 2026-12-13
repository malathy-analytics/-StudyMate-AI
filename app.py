import streamlit as st
import re

from ai_engine import (
    identify_topics,
    generate_questions,
    evaluate_answer
)

from pdf_processor import extract_text, get_full_text

from database import (
    create_database,
    save_score,
    get_weak_topics,
    get_overall_average,
    increment_material_count,
    increment_answered_count,
    get_app_stats,
    get_topic_performance
)


# ==================================================
# CREATE DATABASE
# ==================================================

create_database()


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)


# ==================================================
# SESSION STATE
# ==================================================

default_values = {
    "study_text": "",
    "topics": [],
    "questions": [],
    "language": "English",
    "material_count": 0,
    "answered_count": 0,
    "weak_questions": [],
    "weak_topic": ""
}

for key, value in default_values.items():

    if key not in st.session_state:
        st.session_state[key] = value


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

.main {
    background-color: #f7f8fc;
}

.title {
    font-size: 42px;
    font-weight: bold;
    color: #4935a8;
}

.subtitle {
    font-size: 18px;
    color: #666666;
}

.stButton>button {
    background-color: #5946c7;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 22px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# APPLICATION HEADING
# ==================================================

st.markdown(
    '<p class="title">📚 StudyMate AI</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Your Personal AI Learning Tutor</p>',
    unsafe_allow_html=True
)

st.divider()


# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("📚 StudyMate AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Upload Materials",
        "My Topics",
        "AI Practice",
        "Performance",
        "Settings"
    ]
)


# ==================================================
# HELPER FUNCTIONS
# ==================================================

def extract_list_items(response):

    items = []

    for line in response.splitlines():

        match = re.match(
            r"^\s*(?:\d+[\.\)]|[-*])\s*(.+)",
            line
        )

        if match:
            items.append(match.group(1).strip())

    return items


def extract_score(result):

    score_match = re.search(
        r"Score:\s*(\d+(?:\.\d+)?)\s*/\s*10",
        result,
        re.IGNORECASE
    )

    if score_match:

        score = float(score_match.group(1))

        if 0 <= score <= 10:
            return score

    return None


# ==================================================
# DASHBOARD
# ==================================================

if page == "Dashboard":

    st.header("Welcome to StudyMate AI! 👋")

    st.write(
        "Learn smarter, test your understanding "
        "and improve your knowledge with AI."
    )

    weak_topics = get_weak_topics()

    average_score = get_overall_average()

    material_count, answered_count = get_app_stats()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📚 Study Materials", material_count)

    with col2:
        st.metric("📝 Questions Answered", answered_count)

    with col3:
        st.metric("⚠️ Weak Topics", len(weak_topics))

    with col4:
        st.metric("⭐ Average Score", f"{average_score}/10")

    st.divider()

    st.subheader("📈 Your Learning Progress")

    progress = max(
        0.0,
        min(average_score / 10, 1.0)
    )

    st.progress(progress)

    st.write(
        f"Overall Performance: {average_score}/10 "
        f"({progress * 100:.0f}%)"
    )

    if average_score >= 8:

        st.success(
            "🌟 Excellent work! You have a strong "
            "understanding of your study materials. "
            "Keep it up!"
        )

    elif average_score >= 6:

        st.info(
            "💪 Good progress! Keep practising "
            "to improve your understanding."
        )

    elif average_score > 0:

        st.warning(
            "📖 You have room to improve. Practise "
            "your weak topics regularly and keep learning!"
        )

    else:

        st.info(
            "🚀 Start your learning journey by uploading "
            "your study materials!"
        )

    st.divider()

    st.subheader("🚀 Get Started")

    st.write("1. Upload your PDF or TXT study materials.")
    st.write("2. Let AI identify your important topics.")
    st.write("3. Generate understanding-based questions.")
    st.write("4. Evaluate your answers and improve weak topics.")

    st.divider()

    st.caption(
        "Your learning journey starts here. "
        "Keep improving every day! ❤️"
    )


# ==================================================
# UPLOAD MATERIALS
# ==================================================

elif page == "Upload Materials":

    st.header("📄 Upload Study Materials")

    st.subheader("🗑️ Manage Study Materials")

    if st.session_state.study_text:

        st.info("A study material is currently active.")

        confirm_delete = st.checkbox(
            "I want to delete my current study material",
            key="confirm_delete_material"
        )

        if st.button("Delete Study Material"):

            if confirm_delete:

                st.session_state.study_text = ""
                st.session_state.topics = []
                st.session_state.questions = []
                st.session_state.weak_questions = []
                st.session_state.weak_topic = ""

                for key in [
                    "normal_answer",
                    "weak_practice_answer"
                ]:

                    if key in st.session_state:
                        del st.session_state[key]

                st.success(
                    "Study material and its associated "
                    "topics and questions have been deleted!"
                )

                st.rerun()

            else:

                st.warning(
                    "Please confirm deletion first."
                )

    else:

        st.info("No active study material to delete.")

    st.divider()

    st.subheader("📄 Upload New Study Material")

    st.write(
        "Upload a PDF/TXT or paste your study notes."
    )

    uploaded_file = st.file_uploader(
        "Choose your study material",
        type=["pdf", "txt"]
    )

    pasted_text = st.text_area(
        "Or paste your study notes here",
        height=200
    )

    language = st.selectbox(
        "Choose your learning language",
        ["English", "Tamil"]
    )

    if st.button("Process Study Material"):

        try:

            if uploaded_file is not None:

                pages = extract_text(uploaded_file)

                study_text = get_full_text(pages)

            else:

                study_text = pasted_text.strip()

            if not study_text.strip():

                st.warning(
                    "No readable text found. Please upload "
                    "another file or paste your notes."
                )

            else:

                with st.spinner(
                    "Identifying study topics..."
                ):

                    topic_response = identify_topics(
                        study_text
                    )

                topics = extract_list_items(topic_response)

                if not topics:

                    st.warning(
                        "Could not identify topics. "
                        "Please try again with readable study material."
                    )

                else:

                    st.session_state.study_text = study_text
                    st.session_state.topics = topics
                    st.session_state.language = language
                    st.session_state.questions = []
                    st.session_state.weak_questions = []
                    st.session_state.weak_topic = ""

                    increment_material_count()

                    st.success(
                        "Study material processed successfully!"
                    )

                    st.rerun()

        except Exception as e:

            st.error(f"Processing error: {e}")

    if st.session_state.topics:

        st.subheader("Your Identified Topics")

        for topic in st.session_state.topics:

            st.write("📌", topic)


# ==================================================
# MY TOPICS
# ==================================================

elif page == "My Topics":

    st.header("📖 My Learning Topics")

    if st.session_state.topics:

        for topic in st.session_state.topics:

            st.write("📌", topic)

    else:

        st.info(
            "Upload study material to identify topics."
        )


# ==================================================
# AI PRACTICE
# ==================================================

elif page == "AI Practice":

    st.header("🧠 AI Practice")

    if not st.session_state.study_text:

        st.warning(
            "Please upload study material first."
        )

    elif not st.session_state.topics:

        st.warning(
            "No topics available. Process your material again."
        )

    else:

        selected_topic = st.selectbox(
            "Choose a topic to practise",
            st.session_state.topics,
            key="normal_practice_topic"
        )

        if st.button("Generate Questions"):

            with st.spinner("Generating questions..."):

                response = generate_questions(
                    st.session_state.study_text,
                    selected_topic,
                    st.session_state.language
                )

                st.session_state.questions = (
                    extract_list_items(response)
                )

                if not st.session_state.questions:

                    st.warning(response)

        if st.session_state.questions:

            st.subheader("Understanding-Based Questions")

            selected_question = st.selectbox(
                "Select a question",
                st.session_state.questions,
                key="normal_question"
            )

            student_answer = st.text_area(
                "Write your answer here",
                height=150,
                key="normal_answer"
            )

            if st.button("Evaluate My Answer"):

                if not student_answer.strip():

                    st.warning(
                        "Please write your answer first."
                    )

                else:

                    with st.spinner("Evaluating your answer..."):

                        result = evaluate_answer(
                            st.session_state.study_text,
                            selected_question,
                            student_answer,
                            st.session_state.language
                        )

                    st.subheader("Your Evaluation")

                    st.write(result)

                    score = extract_score(result)

                    if score is not None:

                        save_score(selected_topic, score)

                        increment_answered_count()

                        st.success(
                            f"Your score: {score}/10"
                        )

                    else:

                        st.warning(
                            "The evaluation was received, "
                            "but a score could not be extracted."
                        )


# ==================================================
# PERFORMANCE
# ==================================================

elif page == "Performance":

    st.header("📊 Learning Performance")

    topic_performance = get_topic_performance()

    if topic_performance:

        st.subheader("📈 Topic-wise Performance")

        for topic, average, latest, attempts in topic_performance:

            with st.container(border=True):

                st.markdown(f"### 📚 {topic}")

                col1, col2, col3 = st.columns(3)

                with col1:

                    st.metric(
                        "Average Score",
                        f"{average:.1f}/10"
                    )

                with col2:

                    st.metric(
                        "Latest Score",
                        f"{latest:.1f}/10"
                    )

                with col3:

                    st.metric(
                        "Total Attempts",
                        attempts
                    )

        st.divider()

    weak_topics = get_weak_topics()

    if weak_topics:

        st.subheader("⚠️ Topics That Need More Practice")

        for topic, average_score in weak_topics:

            st.warning(
                f"{topic} — Average score: "
                f"{average_score:.1f}/10"
            )

        st.divider()

        st.subheader("🎯 Weak Topic Practice")

        st.write(
            "Select a topic where you need improvement "
            "and practise it again."
        )

        weak_topic_names = [
            topic for topic, average_score in weak_topics
        ]

        selected_weak_topic = st.selectbox(
            "Choose a weak topic",
            weak_topic_names,
            key="weak_topic_selector"
        )

        if st.button("Practise This Topic"):

            if not st.session_state.study_text:

                st.warning(
                    "Please upload your study material first."
                )

            else:

                with st.spinner(
                    "Generating new practice questions..."
                ):

                    response = generate_questions(
                        st.session_state.study_text,
                        selected_weak_topic,
                        st.session_state.language
                    )

                new_questions = extract_list_items(response)

                if new_questions:

                    st.session_state.weak_questions = new_questions

                    st.session_state.weak_topic = selected_weak_topic

                    st.success(
                        "New practice questions generated!"
                    )

                else:

                    st.warning(response)

        if st.session_state.weak_questions:

            st.divider()

            st.subheader(
                f"🧠 Practising: {st.session_state.weak_topic}"
            )

            practice_question = st.selectbox(
                "Choose a question",
                st.session_state.weak_questions,
                key="weak_practice_question"
            )

            practice_answer = st.text_area(
                "Write your answer",
                height=150,
                key="weak_practice_answer"
            )

            if st.button("Evaluate Practice Answer"):

                if not practice_answer.strip():

                    st.warning(
                        "Please write your answer first."
                    )

                else:

                    with st.spinner("Evaluating your answer..."):

                        result = evaluate_answer(
                            st.session_state.study_text,
                            practice_question,
                            practice_answer,
                            st.session_state.language
                        )

                    st.subheader("Your Evaluation")

                    st.write(result)

                    score = extract_score(result)

                    if score is not None:

                        save_score(
                            st.session_state.weak_topic,
                            score
                        )

                        increment_answered_count()

                        st.success(
                            f"Your new score: {score}/10"
                        )

                        st.info(
                            "Your performance has been updated. "
                            "Check the topic-wise performance above."
                        )

                    else:

                        st.warning(
                            "The evaluation was received, "
                            "but a score could not be extracted."
                        )

    else:

        st.success(
            "🎉 No weak topics recorded yet. Keep practising!"
        )

    if not topic_performance:

        st.info(
            "Complete some practice questions to see your performance."
        )


# ==================================================
# SETTINGS
# ==================================================

elif page == "Settings":

    st.header("⚙️ Settings")

    language = st.selectbox(
        "Choose your preferred language",
        ["English", "Tamil"],
        index=["English", "Tamil"].index(
            st.session_state.language
        )
    )

    st.session_state.language = language

    st.success(
        f"Selected language: {language}"
    )

    st.write(
        "StudyMate AI – Your Personal AI Tutor ❤️"
    )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "StudyMate AI | Learn Smarter. Improve Every Day."
)