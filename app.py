import streamlit as st
from gemini import generate_response
from prompts import (
    EXPLAIN_PROMPT,
    EXAMPLE_PROMPT,
    CODE_PROMPT,
    QUIZ_PROMPT,
    CHALLENGE_PROMPT,
    INTERVIEW_PROMPT,
    REVISION_PROMPT,
    DEBUG_PROMPT,
)
# -----------------------------
# Session State
# -----------------------------
if "history" not in st.session_state:
    st.session_state.history = []
# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Learning Buddy Kaaveri",
    page_icon="🐍",
    layout="centered"
)

# -----------------------------
# Title
# -----------------------------
st.title("🐍 AI Learning Buddy Kaaveri")
st.subheader("Learn Python Programming with AI")

st.write(
    "Choose a Python topic and an activity. "
    "The AI will generate explanations, quizzes, code examples, and more."
)

st.divider()

# -----------------------------
# Topic Input
# -----------------------------
topic = st.text_input(
    "Enter a Python Topic",
    placeholder="Example: Variables, Loops, Functions"
)

# -----------------------------
# Difficulty Level
# -----------------------------
difficulty = st.selectbox(
    "Select Difficulty",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

# -----------------------------
# Activity Selection
# -----------------------------
activity = st.selectbox(
    "Choose an Activity",
    [
        "Explain Concept",
        "Real-Life Example",
        "Code Example",
        "Quiz",
        "Coding Challenge",
        "Debug Code",
        "Interview Questions",
        "Revision Notes"
    ]
)

# -----------------------------
# Extra Input for Debug Mode
# -----------------------------
code_input = ""

if activity == "Debug Code":
    code_input = st.text_area(
        "Paste your Python code here",
        height=200,
        placeholder="Paste your Python code..."
    )

st.divider()

# -----------------------------
# Generate Button
# -----------------------------
generate = st.button("Generate")

# -----------------------------
# Output Area
# -----------------------------
if generate:

    if topic == "":
        st.warning("Please enter a Python topic.")
    else:
        if activity == "Explain Concept":
            prompt = EXPLAIN_PROMPT.format(
                topic=topic,
                difficulty=difficulty
            )
        elif activity == "Real-Life Example":
            prompt = EXAMPLE_PROMPT.format(
                topic=topic,
                difficulty=difficulty
            )
        elif activity == "Code Example":
            prompt = CODE_PROMPT.format(
                topic=topic,
                difficulty=difficulty
            )
        elif activity == "Quiz":
            prompt = QUIZ_PROMPT.format(
                topic=topic,
                difficulty=difficulty
            )

        elif activity == "Coding Challenge":
            prompt = CHALLENGE_PROMPT.format(
                topic=topic,
                difficulty=difficulty
            )

        elif activity == "Interview Questions":
            prompt = INTERVIEW_PROMPT.format(
                topic=topic,
                difficulty=difficulty
            )

        elif activity == "Revision Notes":
            prompt = REVISION_PROMPT.format(
                topic=topic,
                difficulty=difficulty
            )

        elif activity == "Debug Code":
            prompt = DEBUG_PROMPT.format(
                code=code_input
            )

        with st.spinner("🤖 Generating response..."):
            response = generate_response(prompt)
        # Save conversation
        st.session_state.history.append(
            {
                "topic": topic,
                "activity": activity,
                "difficulty": difficulty,
                "response": response
            }
        )

        st.success("✅ Response Generated!")

        with st.container(border=True):
            st.markdown(response)

        # ==========================================
        # Chat History
        # ==========================================

        st.divider()

        st.header("📜 Chat History")

        if st.button("🗑 Clear Chat History"):
            st.session_state.history = []
            st.rerun()

        if len(st.session_state.history) == 0:
            st.info("No history yet.")

        else:

            # Show newest chat first
            for i in range(len(st.session_state.history) - 1, -1, -1):

                item = st.session_state.history[i]

                with st.expander(
                    f"{item['activity']} - {item['topic']}",
                    expanded=False
                ):

                    st.write(f"**Difficulty:** {item['difficulty']}")

                    st.markdown(item["response"])

                    if st.button("🗑 Delete", key=f"delete_{i}"):
                        st.session_state.history.pop(i)
                        st.rerun()