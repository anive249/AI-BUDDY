import streamlit as st

st.set_page_config(
    page_title="AI Buddy",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Buddy")
st.write("Your Personal Study & Life Assistant")

page = st.sidebar.selectbox(
    "Choose a section",
    ["Home", "Study Planner", "My Tasks", "AI Chatbot"]
)

if page == "Home":
    st.header("Welcome to AI Buddy! 🌟")
    st.write("Manage your studies and daily activities.")

elif page == "Study Planner":
    st.header("📚 Study Planner")
    subject = st.text_input("Enter subject")
    topic = st.text_input("Enter topic")

    if st.button("Add Study Topic"):
        if subject and topic:
            st.success(f"Added: {topic} - {subject}")
        else:
            st.warning("Please enter both fields.")

elif page == "My Tasks":
    st.header("✅ My Tasks")

    if "tasks" not in st.session_state:
        st.session_state.tasks = []

    task = st.text_input("Enter your task")

    if st.button("Add Task"):
        if task:
            st.session_state.tasks.append(task)

    for i, item in enumerate(st.session_state.tasks):
        st.write(f"{i+1}. {item}")

elif page == "AI Chatbot":
    st.header("💬 AI Chatbot")
    st.info("AI connection will be added in Part 2.")

    question = st.text_input("Ask something")

    if st.button("Send"):
        if question:
            st.write("Your question:", question)
            st.info("AI response feature is coming in Part 2!")

st.caption("AI Buddy | Version 1.0")
