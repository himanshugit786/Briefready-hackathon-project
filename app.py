import streamlit as st
st.markdown("""
<style>
.stApp {
background: linear-gradient(135deg, #FFF8E1 0%, #E3F2FD 100%);
}
</style>
""", unsafe_allow_html=True)
# 1. THE "AI BRAIN" (We will replace this with a real AI API later)
def analyze_brief(client_message):
    message_lower = client_message.lower()
    
    confirmed = []
    unclear = []
    missing = []
    
    # Simple logic to simulate AI parsing (We will upgrade this later!)
    if "website" in message_lower or "app" in message_lower:
        confirmed.append("Build a website or application")
    if "contact" in message_lower or "form" in message_lower:
        confirmed.append("Include a contact form")
        
    if "modern" in message_lower or "cool" in message_lower or "asap" in message_lower or "jaldi" in message_lower:
        unclear.append("Define 'modern' or 'ASAP' (Need specific design references or exact date)")
        
    # Always check for missing critical info
    if "budget" not in message_lower and "rs" not in message_lower and "$" not in message_lower:
        missing.append("Budget or pricing expectations")
    if "deadline" not in message_lower and "date" not in message_lower and "week" not in message_lower:
        missing.append("Exact deadline or timeline")
    if "content" not in message_lower and "photo" not in message_lower and "text" not in message_lower:
        missing.append("Who will provide the text and images?")

    return confirmed, unclear, missing

# 2. THE WEBSITE UI (Streamlit makes this easy)
st.set_page_config(page_title="BriefReady", page_icon="📋", layout="centered")

st.title("📋 BriefReady")
st.write("Turn vague client messages into clear, actionable project briefs.")

# Input Box
client_message = st.text_area(
    "Paste the client's message here:", 
    height=150,
    placeholder="Example: 'Mujhe ek modern website chahiye, jaldi bana do. Contact form bhi ho.'"
)

# Generate Button
if st.button("✨ Generate Brief", type="primary"):
    if not client_message.strip():
        st.warning("Please paste a message first!")
    else:
        with st.spinner("Analyzing requirements..."):
            # Call our function
            confirmed, unclear, missing = analyze_brief(client_message)
            
            st.success("Brief Generated Successfully!")
            st.divider()
            
            # Display Results in 3 Columns
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("### ✅ Confirmed")
                if confirmed:
                    for item in confirmed:
                        st.markdown(f"- {item}")
                else:
                    st.markdown("- *None explicitly stated*")
                    
            with col2:
                st.markdown("### ⚠️ Unclear")
                if unclear:
                    for item in unclear:
                        st.markdown(f"- {item}")
                else:
                    st.markdown("- *None*")
                    
            with col3:
                st.markdown("### ❌ Missing")
                if missing:
                    for item in missing:
                        st.markdown(f"- {item}")
                else:
                    st.markdown("- *None*")
            
            st.divider()
            st.markdown("### 💡 Suggested Questions for Client:")
            st.info("1. Could you clarify the exact deadline for this project?\n2. Do you have a specific budget range in mind?\n3. Will you be providing the text and images, or should we handle that?")