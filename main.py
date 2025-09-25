import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from textblob import TextBlob
import nltk

# Download required NLTK data (only needs to be done once)
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Generate synthetic data
np.random.seed(42)
n_samples = 100

# Sales data
sales = np.random.randint(10, 100, n_samples)

# Social media mentions (number of posts)
mentions = np.random.randint(0, 50, n_samples)

# Create synthetic social media text data
social_media_text = [
    "Great product! I love it!",
    "This is terrible, don't buy it.",
    "It's okay, nothing special.",
    "I'm really enjoying this.",
    "Waste of money.",
    "Amazing!",
    "Could be better.",
    "Highly recommend!",
    "Disappointed.",
    "It works as expected."
] * (n_samples // 10) + ["Neutral"] * (n_samples % 10) # Ensure length matches

# Create DataFrame
data = pd.DataFrame({'Sales': sales, 'Mentions': mentions, 'SocialMediaText': social_media_text[:n_samples]})

# Sentiment Analysis
def analyze_sentiment_vader(text):
    analyzer = SentimentIntensityAnalyzer()
    vs = analyzer.polarity_scores(text)
    return vs['compound']

def analyze_sentiment_textblob(text):
    analysis = TextBlob(text)
    return analysis.sentiment.polarity

data['Sentiment_Vader'] = data['SocialMediaText'].apply(analyze_sentiment_vader)
data['Sentiment_TextBlob'] = data['SocialMediaText'].apply(analyze_sentiment_textblob)

# Feature Engineering
data['SocialImpact'] = data['Mentions'] * data['Sentiment_Vader']

# Prepare data for modeling
X = data[['Mentions', 'Sentiment_Vader', 'Sentiment_TextBlob', 'SocialImpact']]
y = data['Sales']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
print(f'Mean Squared Error: {mse}')

# Example prediction using new data
new_data = pd.DataFrame({
    'Mentions': [30],
    'Sentiment_Vader': [0.8],
    'Sentiment_TextBlob': [0.6],
    'SocialImpact': [30 * 0.8]
})

predicted_sales = model.predict(new_data)
print(f'Predicted Sales: {predicted_sales[0]:.2f}')