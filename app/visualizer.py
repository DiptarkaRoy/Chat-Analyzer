import matplotlib.pyplot as plt
import seaborn as sns

def plot_response_times(df):
    plt.figure(figsize=(8,5))
    sns.histplot(df["Response Time"].dropna(), bins=30, kde=True, color='salmon')
    plt.title("Distribution of Response Times (seconds)")
    plt.xlabel("Response Time")
    plt.ylabel("Number of Messages")
    plt.show()

def plot_sentiment(df):
    plt.figure(figsize=(8,5))
    sns.histplot(df["Sentiment"].dropna(), bins=20, kde=True, color='purple')
    plt.title("Distribution of Sentiment Polarity")
    plt.xlabel("Sentiment Score")
    plt.ylabel("Message Count")
    plt.show()