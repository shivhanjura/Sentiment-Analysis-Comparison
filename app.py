import streamlit as st
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from transformers import pipeline
import pandas as pd

st.title("🤖 VADER vs BERT Sentiment Battle")
st.write("Same text, different AI approaches")

# Load both models
sia = SentimentIntensityAnalyzer()
classifier = pipeline("sentiment-analysis", 
                     model="cardiffnlp/twitter-roberta-base-sentiment-latest")

text = st.text_area("Enter text to compare:", 
                   value="the best part was leaving", height=100)

if st.button("Compare Both Models 🚀", type="primary"):
    if text:
        col1, col2 = st.columns(2)
        
        # VADER (Rule-based)
        with col1:
            st.subheader("📊 VADER (Rules)")
            vader_scores = sia.polarity_scores(text)
            st.metric("Compound", f"{vader_scores['compound']:.3f}")
            label = "✅ POS" if vader_scores['compound'] > 0.05 else "❌ NEG" if vader_scores['compound'] < -0.05 else "➖ NEU"
            st.caption(f"Neg: {vader_scores['neg']:.0%} | Pos: {vader_scores['pos']:.0%}")
            st.info(label)
        
        # BERT (AI)
        with col2:
            st.subheader("🧠 BERT (Neural Net)")
            bert_result = classifier(text)[0]
            confidence = bert_result['score']
            st.metric("Confidence", f"{confidence:.1%}")
            bert_label = bert_result['label']
            color = "green" if "POS" in bert_label.upper() else "red"
            st.markdown(f"**{bert_label}**", unsafe_allow_html=True)
        
        st.divider()
        st.success("💡 BERT wins on sarcasm! VADER misses context.")

# Dataset demo
if st.checkbox("Show Airline Tweets Comparison"):
    df = pd.read_csv("Tweets.csv").head(100)  # Sample
    df['vader'] = df['text'].apply(lambda x: sia.polarity_scores(x)['compound'])
    df['bert'] = df['text'].apply(lambda x: classifier(x)[0]['label'])
    
    st.dataframe(df[['text', 'vader', 'bert']].head(10), 
                column_config={"vader": "VADER Score", "bert": "BERT Label"})
    
    st.bar_chart(df['bert'].value_counts())
