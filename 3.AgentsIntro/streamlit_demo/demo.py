import streamlit as st
import time

st.set_page_config(page_title="My App",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded")
sidebar =  st.sidebar.radio("Choose the page", [
    "1. Text & Layout",
    "2. Widgets & re-runs",
    "3. Session state",
    "4. Chat UI Preview"
])

if sidebar == "1. Text & Layout":
    st.title("My First Streamlit App")

    st.header("Introduction")

    st.subheader("About Python")

    st.write("Python is a programming language.")

    st.text("Learning Streamlit is easy!")

    st.caption("This is a small caption.")

    st.code("print('Hello World')", language="python")

    st.markdown("**Hello!** Welcome to Streamlit.")
    st.markdown("# Heading 1")

    st.markdown("## Heading 2")

    st.markdown("**Bold Text**")

    st.markdown("*Italic Text*")

    st.markdown("- Python\n- JavaScript\n- Java")

    left, right = st.columns(2)
    with left:
        st.metric(label="Token used", value = 128, delta = 12)
    with right:
        st.info("st.info / st.succes / st.warning / st.error")
        st.success("st.info / st.succes / st.warning / st.error")
        st.warning("st.info / st.succes / st.warning / st.error")
        st.error("st.")

    st.divider()
    st.subheader("Code")
    st.code("""
    'st.write("Hello world!")',
    """, language="python")

elif sidebar == "2. Widgets & re-runs":
    name = st.text_input(label="Your name", placeholder="Type your name here...")
    mood = st.selectbox(label="Your mood", options=["Happy", "Sad", "Ambivalent"])
    slider = st.slider(label="Enthusiasm", min_value=0, max_value=100, value=50)

    st.write(f"name: {name}, mood: {mood}, slider: {slider}")

    st.divider()

    if st.button("Say hello"):
        st.success(f"Hello {name}! You are {mood} and your enthusiasm is {slider}.")

    counter = 0

    if st.button("Increment"):
        counter += 1
        st.write(f"Counter: {counter}")

    skills = st.multiselect(
    "Choose your skills",
    ["Python", "Java", "React", "SQL"]
    )

    st.write("Your skills:", skills)

    agree = st.checkbox("I agree")

    if agree:
        st.write("Thank you!")

    st.write("Hello")

    name = st.text_input("Enter name")

    st.write("Your name:", name)

    st.write("Script executed")

elif sidebar == "3. Session state":
    st.header("Session state")
    st.markdown(
        """
        Session state allows you to store values that persist across runs.
        """
    )

    if "count" not in st.session_state:
        st.session_state.count = 0

    if st.button("increment"):
        st.session_state.count += 1

    st.write(f"counter : {st.session_state.count}")


    name = st.text_input(
    "Enter your name",
    key="username"
    )

    st.write(st.session_state.username)


    def greet():
        st.session_state.message = "Hello! apro Jello"


    st.button("click for greet", on_click=greet)

    if "message" in st.session_state:
        st.write(st.session_state.message)

    with st.form("student_form"):
        name = st.text_input("Student Name")
        age = st.number_input("Age", min_value=1)

        submitted = st.form_submit_button("Submit")

    if submitted:
        st.write("Name:", name)
        st.write("Age:", age)

    # initialize note as an empty list
    if "note" not in st.session_state:
        st.session_state.note = []
    if "click_count" not in st.session_state:
        st.session_state.click_count = 0

    col_a, col_b, col_c = st.columns(3)

    with col_a:
        if st.button("Click me"):
            st.session_state.click_count += 1
    with col_b:
        if st.button("Reset"):
            st.session_state.click_count = 0
    with col_c:
        st.metric(label="Click count", value=st.session_state.click_count)

    note = st.text_input(label="Note", placeholder="Add a note here...")

    if st.button("Save"):
        st.session_state.note.append(note)
        print(st.session_state.note)

    if "note" in st.session_state:
        for note in st.session_state.note:
            st.write(f"{note}")
    else:
        st.info("there is no notes here add a notes")

    
elif sidebar == "4. Chat UI Preview":
    st.header("Chat UI Preview")
    st.markdown(
        """
        This is a preview of the chat UI.
        """
    )

    if "chat_msg" not in st.session_state:
        st.session_state.chat_msg = []

    for entry in st.session_state.chat_msg:
        with st.chat_message(entry["role"]):
            st.write(entry["content"])

    prompt = st.chat_input("Try asking me anything...")


    if prompt:
        st.session_state.chat_msg.append({"role": "user", "content": prompt.strip()})

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                time.sleep(2)
            st.write("Demo")
            st.session_state.chat_msg.append({"role": "assistant", "content": "Dummy response"})

    
