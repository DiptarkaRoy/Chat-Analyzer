from app.parser import unzip_chat, parse_chat
from app.analyser import clean_and_analyze
from app.sentiment import analyze_sentiment
from app.visualizer import plot_response_times, plot_sentiment

# from app.utils import save_dataframe


def main():
    text_file = unzip_chat("Sample Chat.zip")
    df = parse_chat(text_file)
    df = clean_and_analyze(df)
    df = analyze_sentiment(df)
    # save_dataframe(df, "processed_chat.csv")
    plot_response_times(df)
    plot_sentiment(df)


if __name__ == "__main__":
    main()
