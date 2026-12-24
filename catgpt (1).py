import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="CatGPT", page_icon="🐱")
st.title("🐱 CatGPT")
st.caption("Your purr-fect AI companion")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("New chat"):
    st.session_state.messages = []

try:
    api_key = st.secrets["OPENAI_API_KEY"]
except (KeyError, FileNotFoundError):
    st.info("The site owner needs to configure the AI connection.")
    st.stop()

if not st.session_state.messages:
    st.write("Meow! What would you like to know?")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Ask CatGPT…", max_chars=2000):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        try:
            client = OpenAI(api_key=api_key, timeout=60, max_retries=1)
            with st.spinner("CatGPT is thinking…"):
                response = client.responses.create(
                    model="gpt-4o-mini",
                    instructions="You are CatGPT, a friendly, helpful AI with a playful cat personality. Give accurate answers and use occasional cat puns.",
                    input=st.session_state.messages[-12:],
                    max_output_tokens=800,
                    store=False,
                )
            answer = response.output_text or "Sorry, I could not answer that."
            st.write(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception:
            st.error("Could not connect to AI. The site owner should check the API key, model access and billing.")
