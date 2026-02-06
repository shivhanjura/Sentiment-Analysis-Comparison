import pandas as pd
df = pd.read_csv("Tweets.csv")
from nltk.sentiment.vader import SentimentIntensityAnalyzer
sia = SentimentIntensityAnalyzer()

def get_sentiment(text):
    scores = sia.polarity_scores(text)
    return scores['compound']  # Use compound for overall sentiment

df['sentiment'] = df['text'].apply(get_sentiment)
df['label'] = df['sentiment'].apply(lambda x: 'pos' if x > 0.05 else ('neg' if x < -0.05 else 'neu'))
print(df[['text', 'sentiment', 'label']].head())


import matplotlib.pyplot as plt
counts = df['label'].value_counts()
counts.plot(kind='pie', autopct='%1.1f%%')
plt.title('Sentiment Distribution')
plt.show()
