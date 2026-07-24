# --- Main Chat Interface ---

st.title("🤖 GhostGPT Web Assistant (Real-Time Search)")
st.markdown("""Ask me anything about the web. I'll search for it and explain in steps.""")

if 'messages' not in st.session_state:
    st.session_state['messages'] = [] 

def render_messages():
    container = st.container()
    with container:
        # Show previous turns  
        for user_msg, ai_steps in st.session_state['messages']: 
            with st.chat_message("user"):
                st.markdown(user_msg)
            with st.chat_message("ai"):
                 formatted_text = format_ai_response(ai_steps) if isinstance(ai_steps, list) else ai_steps
                
                if isinstance(formatted_text, str):  <-- This line must be indented!
                     st.write(formatted_text.split("<br><br>")) 

# User Input Section
query_input = st.text_input("Type your question here...", key="user_query", placeholder="e.g., 'Who won the last World Cup?'")

if query_input or (st.button("Send Query")):
    
    user_msg = query_input
    
    # Add to UI list immediately for animation effect  
    with st.chat_message("user"):
        st.markdown(user_msg)
        
        steps_placeholder = st.chat_message("ai").empty() 
        
        ai_steps = [] 

        if user_msg.strip():
            raw_data = get_web_data(user_msg) 
            if isinstance(raw_data, list): 
                ai_steps.append(raw_data[0]) 
                if len(raw_data) > 1: 
                    ai_steps.extend([f"{i}: {r}" for i,r in enumerate(raw_data[1:], start=2)]) 
            
            else: 
                 ai_steps = [raw_data]

            # Final text synthesis  
             final_text = "Based on my search results, I found the following information to answer your question:\n\n" + "\n".join(ai_steps[:3]) 

        steps_placeholder.markdown(final_text.split("<br><br>"))
        
        st.session_state['messages'].append((user_msg, final_text))

# Render existing history if any exists
render_messages()


