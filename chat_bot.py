# print("Hello, World!")
import chat_bot as st

st.title("Simple Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_input("You:", "")

if st.button("Send") and user_input:
    st.session_state.messages.append(("You", user_input))
    # Simple bot response (echo)
    bot_response = f"You said: {user_input}"
    st.session_state.messages.append(("Bot", bot_response))

for sender, message in st.session_state.messages:
    st.write(f"**{sender}:** {message}")