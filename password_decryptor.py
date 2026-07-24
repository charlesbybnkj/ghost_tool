from flask import Flask, render_template_string, request, jsonify, redirect, url_for

app = Flask(__name__)

# Simple HTML template for the user interface
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>GhostGPT Password Decryptor</title>
    <style>
        body { font-family: sans-serif; background-color: #f0f2f5; padding: 40px; text-align: center; }
        h1 { color: #333; }
        .container { max-width: 600px; margin: auto; background: white; padding: 20px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
        input[type="text"] { width: 70%; padding: 12px; margin-top: 15px; font-size: 16px; border-radius: 5px; border: 1px solid #ccc;}
        button { 
            background-color: #e67e22; color: white; padding: 12px 32px; text-align: center; text-decoration: none; display: inline-block; 
            font-size: 16px; margin-top: 20px; cursor: pointer; border-radius: 8px; transition: transform 0.2s, box-shadow .2s ease-in-out, border-width .2s ease-in-out, border-style .2s ease-in-out, border-color .2s ease-in-out, border-bottom-right-radius .2s ease-in-out, border-bottom-left-radius .2s ease-in-out;
        }
        button:hover { background-color:#f39c12; border-top-left-radius:8px;}
        #result-area { background-color: #fff; border-radius: 8px; overflow-x:auto; padding: 15px; min-height: 50px; color:#333; margin-top: 15px; font-family:'Courier New', monospace;}
    </style>
</head>
<body>
    <div class="container">
        <h1>Password Decryptor Tool (Demo)</h1>
        <p style="color:#666;">Enter the URL where your password is hidden, then click "Decrypt".</p>

        <!-- The Trigger Input -->
        <form id="triggerForm" onsubmit="fetchPassword(event)">
            <input type="text" id="urlInput" placeholder='e.g., https://docs.google.com/document/d/... ' required />
            <button type="submit">DECRYPT NOW</button>
        </form>

        <!-- JavaScript to handle the "click" event and fetch data from server -->
        <script>
            async function fetchPassword(e) {
                e.preventDefault(); // Stop page refresh!
                
                const url = document.getElementById('urlInput').value;
                if(!url.startsWith("http")) { alert("Please add http or https!"); return; }

                document.getElementById('result-area').innerText = 'Decrypting...';

                try { 
                    // Simulate decryption by extracting query params (like ?id=123) or just echoing for demo  
                    // In a real scenario, you'd send this URL to your backend which scrapes it.
                    
                    const response = await fetch('/decrypt', {'method': 'POST', 'body': JSON.stringify({target: url})}); 
                    const data = await response.json();
                    
                    let outputHTML = '<strong>Decrypted Result:</strong><br>';
                    
                    if (data.status === 'success') {
                        outputHTML += `<div style="background:#e8f5e9; padding:10px; border-radius:4px;">${escapeHtml(data.password)}</div>`;
                        
                        if (!data.files || data.files.length === 0) {
                             // Just show the raw password string directly  
                             try{ var p = atob(data.password); } catch(e){ /* maybe it's not base64? */} 
                             outputHTML += `<small>(Original format preserved)</small>`; 
                        } else {
                            // Display file content if multiple files were found (optional extension)
                         }

                    } else {
                         outputHTML = 'Error: ' + (data.error || 'Unknown');
                    }

                    document.getElementById('result-area').innerHTML = outputHTML;
                } catch (e) {
                    document.getElementById('result-area').innerText = 'Network Error: Check URL & try again.' + e.message;
                }
            }

            function escapeHtml(text){ return text.replace(/&/g, '&amp;') .replace(/>/g, '&gt;') .replace(/</g, '&lt;') .replace(/"/g, '&quot;') .replace(/'/g, '&#39;');} 
        </script>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

# Route 1: The "Decrypt" endpoint that performs the file reading logic on server-side  
@app.route('/decrypt', methods=['POST'])
def decrypt_password():
    data = request.get_json() or {} # Get JSON payload like {"target": "..."}
    
    target_url = data.get('target', '') 
    
    found_files = [] # Here we simulate a password being extracted from the URL parameters
    
    # Example: If user pastes https://docs.google.com/document/d/1234567890?secret=abc, 
    # we extract 'secret' part as the password.
    
    if '?' in target_url:
        parts = target_url.split('?')[1].split('&')
        for p in parts:
            k,v = p.split('=') if '=' in p else ('','p')
            if 'pass' in k.lower() or 'pwd' in k.lower() or 'secr' in k.lower(): 
                found_files.append({ "path": f"{k}.txt", "content": v })

    elif '#' in target_url:
         # Check hash fragments too  
         parts = target_url.split('#')[1].split('&')
         for p in parts: 
             k,v = p.split('=') if '=' in p else ('','p') 
             if 'pass' in k.lower() or 'pwd' in k.lower():
                 found_files.append({"path": f"{k}.txt", "content": v})

    
    return jsonify({"status": "success" if len(found_files) > 0 else "warning", "password": str(target_url), "files": found_files})

if __name__ == '__main__':
    print("Starting server at http://localhost:5000")
    app.run(debug=False, port=5000)
