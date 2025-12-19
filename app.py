import streamlit as st
import pickle
import time
import preprocessing

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

st.set_page_config(
    page_title="Twitter Sentiment Engine",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
<style>
    .main-header {
        font-size: 3.5rem;
        background: linear-gradient(135deg, #fff 0%, #8a2be2 50%, #1e90ff 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        font-weight: 800;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        letter-spacing: 3px;
        font-weight: 500;
        margin-top: 0;
        margin-bottom: 2rem;
    }
    
    .divider {
        border-top: 2px solid #667eea;
        margin: 2rem 0;
        opacity: 0.3;
    }
    
    .stButton > button {
        width: 100%;
        border-radius: 10px;
        font-weight: 600;
        padding: 0.75rem;
        transition: all 0.3s ease;
        border: none;
        margin: 0.5rem 0;
    }
    

    .analyze-btn {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white;
    }
    
    .clear-btn {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%) !important;
        color: white;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 7px 20px rgba(102, 126, 234, 0.4);
    }
    
    .stTextArea textarea {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        font-size: 16px;
        padding: 15px;
    }
    
    .stTextArea textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 2px rgba(102, 126, 234, 0.2);
    }
</style>
""", unsafe_allow_html=True)


def main():
    st.markdown('<h1 class="main-header">Twitter Sentiment Engine</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">ADVANCED AI-POWERED ANALYSIS</p>', unsafe_allow_html=True)
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown("### 📝 Enter Review Text")


    col1, col2 = st.columns([3, 1])
    with col1:
        review_text = st.text_area(
            "",
            height=200,
            placeholder="Type or paste your review text here...",
            label_visibility="collapsed"
        )

    with col2:
        st.markdown("#### Actions")
        analyze_btn = st.button(
            "🚀 Analyze Sentiment",
            key="analyze",
            use_container_width=True
        )
        clear_btn = st.button(
            "🗑️ Clear",
            key="clear",
            use_container_width=True
        )

    st.markdown('</div>', unsafe_allow_html=True)

    if clear_btn:
        st.rerun()

    if analyze_btn and review_text:
        with st.spinner("🔍 Analyzing sentiment..."):
            time.sleep(1.5) 

            review_text = preprocessing.preprocess(review_text)
            X = vectorizer.transform([review_text])
            prediction = model.predict(X)[0] # 0 or 1 or 2

            st.markdown("### 📊 Analysis Result")
            if prediction >= 1:
                st.success("✅ **POSITIVE SENTIMENT**")
                with col2:
                    st.markdown("<h1 style='text-align: center;'>😊</h1>", unsafe_allow_html=True)

            else:
                st.error("❌ **NEGATIVE SENTIMENT**")
                with col2:
                    st.markdown("<h1 style='text-align: center;'>😞</h1>", unsafe_allow_html=True)
               
    elif analyze_btn and not review_text:
        st.warning("⚠️ Please enter review text before analyzing.")

if __name__ == "__main__":
    main()


# TEST DATA - Sample Comments for Sentiment Analysis
POSITIVE_SAMPLES = [
    "I absolutely love this! Great job 👏",
    "This is amazing, keep up the good work 💯",
    "So happy with this update, it made my day 😊",
    "Best service I've used in a long time!",
    "Highly recommended, everything works perfectly 🔥",
    "This app just keeps getting better and better!",
    "Excellent experience, no complaints at all."
]

NEGATIVE_SAMPLES = [
    "This is really disappointing 😒",
    "Worst experience ever, not recommended.",
    "The update completely broke the app.",
    "I regret using this, total waste of time.",
    "Customer support is terrible.",
    "Nothing works as expected, very frustrating.",
    "I expected much better than this."
]