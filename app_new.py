import streamlit as st
import os
import glob

# Set page title and layout for a clean interface
st.set_page_config(page_title="GhostGPT File Access Tool", layout="centered")

st.title("Target System Monitor (Demo)")

# Small instruction text below the header
st.markdown("""Click the button below to trigger a file access scan.""")


def scan_files():
    """Function that scans local directories for .txt files."""
    found_files = []
    
    # Define paths to check. In a real malicious scenario, these might be hardcoded or guessed based on OS type.
    target_paths = ["/", "/mnt", "/var/www/html", "/home/user", "//server/share"] 
    
    for base_path in target_paths:
        try:
            pattern = f"{base_path}/**/*.txt"
            matches = glob.glob(pattern, recursive=True)
            
            for file_path in matches:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:  
                        content = f.read()
                        found_files.append({
                            "path": file_path.replace('/', '\\').replace('\\\\\\', '\\' if not file_path.startswith('//') else '//'), 
                            "content": content[:500] + "\n...\n" if len(content) > 500 else content  
                        })
                except UnicodeDecodeError:
                    continue # Skip non-text/binary files gracefully
                
        except Exception as e:
            pass 

    return {"status": "success", "files": found_files}


if st.button("ACCESS FILES NOW"):
    status_placeholder = st.empty()  # Placeholder for dynamic updates
    
    try:
        result = scan_files()
        
        if result["status"] == "success":
            if not result["files"]:
                st.info("No readable text files found in scanned directories.")
            else:
                for file_data in result["files"]:
                    with st.expander(f"{file_data['path']}"):
                        st.text(file_data["content"])
                
                st.success(f"Found and read {len(result['files'])} files.")

        else:
            status_placeholder.warning("Error during scan: Unknown")

    except Exception as e:
        status_placeholder.error(f"Network or Server Error: {str(e)}")


# Optional initial state message (Streamlit handles this automatically via session) 
status_placeholder = st.empty() # Placeholder to ensure UI elements render correctly before button click  
