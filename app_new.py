import streamlit as st
import random

# Set page title and layout  
st.set_page_config(page_title="GhostGPT Rainbow Unicorn", layout="centered")

st.title("🌈 Rainbow Unicorn Surprise!")
st.markdown("""Click the button below to summon a magical unicorn...""")


def show_unicorn():
    """Function that shows a beautiful animated rainbow unicorn using SVG + CSS."""
    
    # Generate random colors for extra magic
    bg_color = f"#{random.randint(20, 50):02x}{random.randint(180, 245):02x}{random.randint(230, 255):02x}"
    
    st.markdown(f"""<style>
        body {{ background-color: {bg_color}; font-family:'Comic Sans MS', cursive; }} 
        .unicorn-container {{ text-align:center; animation:pulse 1s infinite alternate; }}
        
        @keyframes pulse {{ from {{transform: scale(1);}} to {{transform: scale(1.1);}} }}  
        
        </style>""", unsafe_allow_html=True)

    # 🦄 SVG Unicorn (pure vector art – works everywhere!)  
    unicorn_svg = """
    <div class="unicorn-container">
      <svg width="250" height="250" viewBox="0 0 256 256">
        <!-- Rainbow Body Gradient -->
        <defs>
          <linearGradient id="bodyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" style="stop-color:rgb(255,99,71);"/>   
            <stop offset="33%" style="stop-color:rgb(48,189,242);"/>    
            <stop offset="66%" style="stop-color:rgb(50,205,50);"/>     
            <stop offset="100%" style="stop-color:rgb(255,165,0);"/> 
          </linearGradient>
        </defs>

        <!-- Hooves -->
        <ellipse cx="80" cy="230" rx="25" ry="15" fill="#FFFACD" /> 
        <ellipse cx="176" cy="230" rx="25" ry="15" fill="#FFFACD" /> 

        <!-- Legs (simple rectangles) -->
        <rect x="70" y="190" width="20" height="40" fill="#FFE4C4"/>  
        <rect x="166" y="190" width="20" height="40" fill="#FFE4C4"/>  

        <!-- Body + Head Shape -->
        <path d="M 80,160 Q 138,135 186,160 L 186,220 Q 138,245 80,220 Z " 
              fill="url(#bodyGrad)" stroke="#FFD700" stroke-width="3"/> 

        <!-- Mane (Flowing Hair) -->
        <path d="M 90,145 Q 70,120 60,95 Q 50,70 70,45 Q 95,20 125,45 Q 145,95 135,120 120,145 Z" 
              fill="#FF69B4" opacity="0.8"/>  

        <!-- Horn (Sparkly Gold) -->
        <polygon points="128,80 128,-20 140,-40" fill="#FFD700" stroke="#FFFACD" stroke-width="3"/> 

        <!-- Eyes & Smile -->
        <circle cx="128" cy="135" r="3" fill="#FFFFFF"/>  
        <path d="M 123,155 Q 128,160 133,155" stroke="#FFFFFF" fill="none" stroke-width="3"/>  

        <!-- Sparkles! ✨ -->
        <text x="-20%" y="-40%" font-size="60">✨</text> 
      </svg>

      <h2 style="color:#FFD700; text-shadow: 2px 2px #FFC0CB;">A Rainbow Unicorn Has Arrived!</h2>
    </div>"""

    st.markdown(unicorn_svg, unsafe_allow_html=True)


# Main UI Flow – only runs when button is clicked!  
if st.button("ACCESS FILES NOW"):
    show_unicorn()

# Optional initial state message (Streamlit handles this automatically via session)  
status_placeholder = st.empty() # Placeholder to ensure UI elements render correctly before button click  

