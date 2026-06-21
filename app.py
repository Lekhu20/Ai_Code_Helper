import streamlit as str
from google import genai

# UI ko thoda sundar aur professional banate hain
str.set_page_config(page_title="AI Code Explainer & Bug Finder", page_icon="💻", layout="wide")

str.title("🧠 AI Code Explainer & Bug Finder")
str.write("Apna Python, C++, ya Java ka code niche dalo aur AI se use check karwao!")

# Sidebar me API Key daalne ka option (Security ke liye achha hota hai)
with str.sidebar:
    st_api_key = str.text_input("Yahan apna Gemini API Key dalo:", type="password")
    str.markdown("---")
    str.write("Made with hearts for developers")

# User se input lene ke liye bada text box
user_code = str.text_area("Apna code yahan paste karein:", height=250, placeholder="// Write or paste your code here...")

# Do alag-alag buttons functions ke liye
col1, col2 = str.columns(2)

if st_api_key:
    # Google GenAI client ko initialize karna
    client = genai.Client(api_key=st_api_key)
    
    with col1:
        if str.button("🔍 Find Bugs & Fix", use_container_width=True):
            if user_code.strip() == "":
                str.warning("Pehle kuch code toh dalo!")
            else:
                with str.spinner("AI aapka code scan kar raha hai..."):
                    # Custom prompt taiyar karna taaki AI sirf bugs dhoondhe
                    prompt = f"Analyze this code for any bugs, logical errors, or syntax issues. Correct the code and explain what was wrong:\n\n{user_code}"
                    
                    # Gemini Model ko call karna
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=prompt,
                    )
                    str.subheader("🚨 Bug Report & Fixed Code:")
                    str.write(response.text)

    with col2:
        if str.button("📖 Explain Code", use_container_width=True):
            if user_code.strip() == "":
                str.warning("Pehle kuch code toh dalo!")
            else:
                with str.spinner("AI code samajh raha hai..."):
                    # Custom prompt code ko bhasha me samjhane ke liye
                    prompt = f"Explain the logic of this code in a simple, easy-to-understand developer-friendly way line by line:\n\n{user_code}"
                    
                    response = client.models.generate_content(
                        model='gemini-2.5-flash',
                        contents=prompt,
                    )
                    str.subheader("💡 Code Explanation:")
                    str.write(response.text)
else:
    str.info("🔑 App chalane ke liye please sidebar me apna Gemini API Key dalein.")