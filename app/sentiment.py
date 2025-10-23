from textblob import TextBlob

emoji_sentiment = {
    "😀": 1,
    "😃": 1,
    "😄": 1,
    "😊": 1,
    "❤️": 1,
    "😡": -1,
    "😠": -1,
    "😢": -1,
    "😞": -1,
    "💔": -1,
}


def get_emoji_score(text):
    return sum(emoji_sentiment.get(c, 0) for c in text if c in emoji_sentiment)


def combined_sentiment(text):
    text_score = TextBlob(text).sentiment.polarity  # type: ignore
    emoji_score = get_emoji_score(text)
    return text_score + 0.2 * emoji_score  # weight emojis


def analyze_sentiment(df):
    df["Sentiment"] = df["Message"].apply(combined_sentiment)
    df["Sentiment Label"] = df["Sentiment"].apply(
        lambda x: "Positive" if x > 0 else ("Negative" if x < 0 else "Neutral")
    )
    
    return df
