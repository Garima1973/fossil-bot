import streamlit as st
import os
import subprocess

# 1. PAGE SETUP
st.set_page_config(page_title="Fossil Bot", layout="wide")
st.title("🦖 Fossil Bot: The Git-Powered AI")
st.markdown("### I don't use a database. I use **Git** to fossilize memories.")

# 2. SIDEBAR - THE TIME MACHINE
st.sidebar.header("⏳ Time Machine (Git Log)")
if st.sidebar.button("Refresh History"):
    try:
        # Get the last 5 commits (memories) from Git
        log = subprocess.check_output("git log --oneline -n 5", shell=True).decode()
        st.sidebar.code(log)
    except:
        st.sidebar.write("No fossils found yet.")

# 3. CHAT INTERFACE
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. THE CHAT LOOP
if prompt := st.chat_input("Talk to me..."):
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # CALL THE BRAIN (Ollama)
    with st.spinner("Thinking..."):
        try:
            # We ask Phi3 to be the bot
            cmd = f'ollama run phi3 "You are a helpful assistant. User said: {prompt}"'
            # Run the command in the background
            bot_reply = subprocess.check_output(cmd, shell=True).decode()
        except Exception as e:
            bot_reply = f"Error: {e}"

    # Display bot response
    with st.chat_message("assistant"):
        st.markdown(bot_reply)
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

    # 5. FOSSILIZE MEMORY (Save to Git)
    # Save the conversation to a text file
    with open("memory.txt", "a") as f:
        f.write(f"User: {prompt} | Bot: {bot_reply}\n")
    
    # Git commands to save the snapshot
    os.system("git add memory.txt")
    os.system(f'git commit -m "Memory: {prompt}"')
    
    st.success("✅ Memory Fossilized in Git!")