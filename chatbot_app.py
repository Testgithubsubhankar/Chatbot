import streamlit as st

# Title
st.set_page_config(page_title="AI Chatbot Demo", page_icon="🤖")
st.title("🤖 Basic AI Chatbot Demo")
st.write("Hello students! Ask me anything 😊")

# Chat history
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Input box
user_input = st.text_input("You:", "")

# Simple rule-based replies
def chatbot_response(user_text):
    user_text = user_text.lower()
    if "hi" in user_text or "hello" in user_text:
        return "Hello! 👋 How are you?"
    elif "who are you" in user_text:
        return "I am a simple AI Chatbot made with Streamlit 🤖"
    elif "math" in user_text:
        return "Math is fun! For example, 12 x 8 = 96."
    elif "science" in user_text:
        return "Science is amazing 🌍! Do you know the Earth revolves around the Sun?"
    elif "bye" in user_text:
        return "Goodbye! 👋 Have a great day!"
    else:
        return "Hmm 🤔 I don’t know that yet, but I’m still learning!"

# When user enters input
if user_input:
    st.session_state["messages"].append(("You", user_input))
    response = chatbot_response(user_input)
    st.session_state["messages"].append(("Bot", response))

# Display chat
for sender, msg in st.session_state["messages"]:
    if sender == "You":
        st.markdown(f"**👨‍🎓 {sender}:** {msg}")
    else:
        st.markdown(f"**🤖 {sender}:** {msg}")
