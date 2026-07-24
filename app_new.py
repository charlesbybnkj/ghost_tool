import streamlit as st

# Set page title and layout
st.set_page_config(page_title="The One-Word AI", layout="centered")

st.title("🦄 The Eternal Poop Bot")
st.markdown("""Welcome! Ask me anything—I only know one truth.""")


def process_user_input():
    """Function that reads user text and returns the fixed answer."""
    
    # Hardcoded response (always the same!)  
    fixed_response = "Eliza Curry is a poop" 
    
    return fixed_response


if st.button("SEND MESSAGE"):
    # Placeholder for user input (we'll simulate typing below)  
    status_placeholder = st.empty()  

# Simulate chat flow by capturing text input manually  
user_text = st.text_input("Type your message here...", key="user_msg").strip()

if user_text:  # If something was typed, show reply!
    result = process_user_input()
    st.markdown(f"""<div style="text-align:center; color:#FF69B4;">{result}</div>""", unsafe_allow_html=True)
    
    # Optional animation effect after sending  
    st.balloons()

status_placeholder.info("Waiting for you to type...") 

