import streamlit as st
from googlesearch import search 
import re 

# --- Configuration ---
st.set_page_config(page_title="GhostGPT Web Assistant", layout="wide")

# Simulated "AI Brain" State
chat_history = []  # Stores [user_msg, ai_steps] pairs
session_key = "web_session"

def get_web_data(query):
    """Simulates fetching data from the web."""
    if not query: return None
    
    try:
        # Use Google Search API (free tier) to find results
        links = list(search(query, tld="com", advanced=True, language="en", num_results=5))
        
        if len(links) == 0: 
            return ["No specific pages found for your search. Try a broader term!"]
            
        summary_parts = []
        for link in links[:3]: # Take top 3 results per step to keep it fast
            title = link.title() or "" 
            desc = link.desc() or "No description available."
            
            # Clean up text slightly for the demo
            summary_parts.append(f"🔍 **Source:** {title}")
            summary_parts.append(f"*{desc}*")
            
    except Exception as e:
        return [f"**System Check Error:** Could not connect to web servers ({e}). Try again later."]

def format_ai_response(steps):
    """Formats a multi-step response into chat history."""
    formatted_text = ""
    for i, part in enumerate(steps, 1):
        prefix = f"<span style='color:#007bff; font-weight:bold;'>Step {i}:</span> " if i > 1 else "<span style='color:#28a745; font-weight:bold;'>Response Start</span>" # Simple color coding if needed
        formatted_text += part + "<br><br>" 
    
    return formatted_text.strip()

# --- Main Chat Interface ---

st.title("🤖 GhostGPT Web Assistant (Real-Time Search)")
st.markdown("""Ask me anything about the web. I'll search for it and explain in steps.""")

# Initialize session state for chat history
if 'messages' not in st.session_state:
    st.session_state['messages'] = [] 

def render_messages():
    """Renders all past messages from our simulated history list."""
    container = st.container()
    with container:
        # Show previous turns
        for user_msg, ai_steps in st.session_state['messages']: 
            with st.chat_message("user"):
                st.markdown(user_msg)
            with st.chat_message("ai"):
                formatted_text = format_ai_response(ai_steps) if isinstance(ai_steps, list) else ai_steps
                
                # Use markdown to support HTML-like steps if we want fancy rendering later  
                # But for now simple text is safest across browsers  
                if isinstance(formatted_text, str): 
                     st.write(formatted_text.split("<br><br>")) 

# User Input Section
if len(st.query_params.get('page', [None])[0]) > 1: 
    query_input = st.text_input("Type your question here...", key="user_query", placeholder="e.g., 'Who won the last World Cup?'")

elif not query_input: # Initial state
    pass 

if query_input or (st.button("Send Query")):
    
    user_msg = query_input
    
    # Add to UI list immediately for animation effect
    with st.chat_message("user"):
        st.markdown(user_msg)
        
        # Simulate "AI Thinking" visual cue  
        steps_placeholder = st.chat_message("ai").empty() 
        
        ai_steps = [] 

        if user_msg.strip():
            # 1. Fetch Data Step
            raw_data = get_web_data(user_msg) 
            if isinstance(raw_data, list): 
                ai_steps.append(raw_data[0]) 
                if len(raw_data) > 1: 
                    ai_steps.extend([f"{i}: {r}" for i,r in enumerate(raw_data[1:], start=2)]) 
            
            else: 
                 ai_steps = [raw_data]

            # 2. Synthesize Answer (Simulated Logic - In real app use LLM here)
             final_text = "Based on my search results, I found the following information to answer your question:\n\n" + "\n".join(ai_steps[:3]) 

        steps_placeholder.markdown(final_text.split("<br><br>"))
        
        st.session_state['messages'].append((user_msg, final_text))

# Render existing history if any exists
render_messages()

