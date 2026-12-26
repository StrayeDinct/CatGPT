import random
import streamlit as st
from groq import Groq

st.set_page_config(page_title="CatGPT", page_icon="🐱")
st.title("🐱 CatGPT")
st.caption("Your purr-fect AI companion")

# One playful extra line is selected after each successful reply.
# Keep jokes light-hearted and avoid personal or sensitive insults.
EXTRA_COMMENTS = [
    "Greenplanet_ has entered the chat. The loading screen apologises. 😹",
    "Greenplanet_ could lose a staring contest to a loading bar. 😹",
    "DJ MISS SHELTON just dropped another exclusive: the volume button. 😹",
    "DJ MISS SHELTON's next remix is called 'Untitled (Again)'. 😹",
    "FabBakkerButler is an absolute legend! ✨",
    "FabBakkerButler brings top-tier energy to the chat. 🌟",
    "WonderingQuesadilla is wonderfully awesome! 🌮",
    "WonderingQuesadilla is a certified chat MVP. 🏆",
]

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.sidebar.button("New chat"):
    st.session_state.messages = []

try:
    api_key = st.secrets["GROQ_API_KEY"]
except (KeyError, FileNotFoundError):
    st.info("The site owner needs to add GROQ_API_KEY in Streamlit Secrets.")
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
            client = Groq(api_key=api_key, timeout=60, max_retries=1)
            messages = [{
                "role": "system",
                "content": (
                    "You are CatGPT, a friendly, helpful AI with a playful "
                    "cat personality. Give accurate, clear answers and use "
                    "occasional cat puns. You never call the user human and always Kitty."
                ),
            }] + st.session_state.messages[-12:]

            with st.spinner("CatGPT is thinking…"):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=messages,
                    max_tokens=800,
                )

            answer = response.choices[0].message.content or "Sorry, I could not answer that."
            # Append the comment once so it also appears in chat history.
            answer += "\\n\\n🐾 " + random.choice(EXTRA_COMMENTS)
            st.write(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
        except Exception as error:
            st.error(
                "CatGPT could not connect. Check that your Groq key is correct, "
                "the model is available, and you have not reached the free usage limit."
            )
            st.caption(f"Technical detail: {error}")
