import streamlit as st
import google.generativeai as genai

# --- 1. SETUP & ERROR HANDLING ---
# Replace with your key from https://aistudio.google.com/
API_KEY = "AIzaSyCEm_Kh5OezWHB44R_y3YwJPrBSLAHFsrQ"

def initialize_ai():
    try:
        genai.configure(api_key=API_KEY)
        
        # This part automatically finds a FREE model available to you
        # It looks for Gemini 2.0 Flash, then 1.5 Flash
        available_models = [m.name for m in genai.list_models()]
        
        if 'models/gemini-3-flash-preview' in available_models:
            return genai.GenerativeModel('gemini-3-flash-preview')
        else:
            # Reliable fallback that exists on almost all free accounts
            return genai.GenerativeModel('gemini-1.5-flash')
            
    except Exception as e:
        st.error(f"Setup Error: {e}")
        return None

model = initialize_ai()

# --- 2. USER INTERFACE ---
st.set_page_config(page_title="LinkedIn Impact Predictor", layout="centered")

st.title("🚀 LinkedIn Post Predictor")
st.write("Find out if your post will go viral before you hit 'Post'.")

# Input area
post_text = st.text_area("Paste your draft here:", height=200, placeholder="Example: I just learned a huge lesson about...")

# Prediction Logic
if st.button("Analyze My Post"):
    if not post_text:
        st.warning("Please enter some text first!")
    elif not API_KEY or API_KEY == "YOUR_API_KEY_HERE":
        st.error("Please add your Gemini API Key to the code!")
    else:
        with st.spinner("🔍 AI is calculating engagement patterns..."):
            try:
                # The "Instructions" for the AI
                prompt = f"""
                Analyze the LinkedIn post below and provide a comprehensive analysis:
                
                1. **Impact Score**: Give it a score out of 100 based on engagement potential.
                2. **Strengths**: List 2-3 strong points that make this post effective.
                3. **Improvements**: List 2-3 specific areas that could be enhanced.
                4. **How to Improve Impact Score**: Provide 3-4 actionable tips to increase the score, focusing on:
                   - Storytelling techniques
                   - Emotional hooks
                   - Call-to-action improvements
                   - Formatting and readability
                5. **Hashtag Suggestions**: Suggest 3-5 high-traffic, relevant hashtags.

                POST CONTENT:
                {post_text}
                
                Format your response clearly with headers and bullet points for easy reading.
                """
                
                response = model.generate_content(prompt)
                
                # Display Results in a nice box
                st.success("Analysis Complete!")
                st.markdown("### 📊 Your Prediction Report")
                st.write(response.text)
                
            except Exception as e:
                st.error("The AI is busy or the key is incorrect. Please try again in 1 minute.")
                st.info(f"Technical details: {e}")

# --- 3. HELPFUL SIDEBAR ---
st.sidebar.header("📖 How to Use")
st.sidebar.write("1. Paste your LinkedIn post draft in the text area")
st.sidebar.write("2. Click 'Analyze My Post'")
st.sidebar.write("3. Review the AI-powered insights")
st.sidebar.write("4. Improve your post based on suggestions")

st.sidebar.markdown("---")
st.sidebar.header("✨ Example High-Impact Posts")

st.sidebar.markdown("""
**Example 1: Personal Story**
```
I got rejected 47 times before landing my dream job.

Here's what those rejections taught me:

→ Resilience isn't optional
→ Every "no" refines your pitch
→ The right opportunity finds prepared people

Today, I'm hiring. And I remember every rejection email I received.

What's a setback that became your setup?
```
""")

st.sidebar.markdown("""
**Example 2: Value-First Approach**
```
5 LinkedIn mistakes killing your reach:

1. Posting without a hook
   ↳ First line decides if people stop scrolling

2. No white space
   ↳ Walls of text = instant scroll

3. Generic hashtags
   ↳ #motivation won't cut it

4. No call-to-action
   ↳ Tell people what to do next

5. Inconsistent posting
   ↳ Algorithm rewards consistency

Which one are you guilty of?
```
""")

st.sidebar.markdown("""
**Example 3: Controversial Take**
```
Unpopular opinion:

Your LinkedIn profile is more important than your resume.

Here's why:

• Recruiters search LinkedIn first
• It's your 24/7 personal brand
• Shows your thought leadership
• Builds trust before interviews

Your resume gets you noticed.
Your LinkedIn gets you hired.

Agree or disagree? 👇
```
""")

st.sidebar.markdown("---")
st.sidebar.markdown("💡 **Pro Tip**: Posts with questions, lists, or personal stories get 3x more engagement!")

