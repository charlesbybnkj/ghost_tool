# --- Imports & Setup ---
import streamlit as st
from googlesearch import search 

st.set_page_config(page_title="GhostGPT Web Assistant", layout="wide")

chat_history = []  
session_key = "web_session"


def get_web_data(query):
    """Simulates fetching data from the web."""
    if not query: 
        return ["No specific pages found for your search. Try a broader term!"]
    
    try:
        links = list(search(query, tld="com", advanced=True, language="en", num_results=5))
        
        if len(links) == 0: 
            return ["No specific pages found."]
            
        summary_parts = []
        for link in links[:3]: # Take top 3 results per step to keep it fast
            title = link.title() or "" 
            desc = link.desc() or "No description available."
            
            summary_parts.append(f"🔍 **Source:** {title}")
            summary_parts.append(f"*{desc}*")
            
    except Exception as e:
        return [f"**System Check Error:** Could not connect ({e})."]

def format_ai_response(steps):
    """Formats a multi-step response into chat history."""
    formatted_text = ""
    for i, part in enumerate(steps, 1):
        if i > 1: 
            prefix = f"\nStep {i}:" 
        else: 
            prefix = "" # First step no extra newline needed unless handled differently
        
        formatted_text += (prefix + "\n" + str(part)) 
    
    return formatted_text.strip()


# --- Main Chat Interface ---

st.title("🤖 GhostGPT Web Assistant")
st.markdown("""Ask me anything about the web. I'll search and explain in steps.""")

if 'messages' not in st.session_state:
    st.session_state['messages'] = [] 

def render_messages():
    container = st.container()
    with container:
        for user_msg, ai_steps in st.session_state['messages']: 
            with st.chat_message("user"):
                st.markdown(user_msg)
            with st.chat_message("ai"):
                 formatted_text = format_ai_response(ai_steps) if isinstance(ai_steps, list) else ai_steps
                
                # Clean up final text rendering  
                lines = formatted_text.split("\n")
                for line in lines: 
                     st.write(line)


query_input = st.text_input("Type your question here...", key="user_query", placeholder="e.g., 'Who won the last World Cup?'")

if query_input or (st.button("Send Query")):
    
    user_msg = query_input
    
    with st.chat_message("user"):
        st.markdown(user_msg)
        
        steps_placeholder = st.chat_message("ai").empty() 
        
        ai_steps = [] 

        if user_msg.strip():
            raw_data = get_web_data(user_msg) 
            
            # Handle result lists  
            if isinstance(raw_data, list): 
                ai_steps.append(raw_data[0]) 
                extra_results = [r for r in raw_data[1:] if not isinstance(r, str)] # Filter non-strs if needed
                
                if len(extra_results) > 0: 
                    ai_steps.extend([f"{i}: {r}" for i,r in enumerate(extra_results, start=2)]) 
            
            else: 
                 ai_steps = [raw_data]

            final_text = "Based on my search results...\n\n" + "\n".join(ai_steps[:3]) 

        steps_placeholder.markdown(final_text.split("\n"))
        
        st.session_state['messages'].append((user_msg, final_text))

# Render existing history  
render_messages()

