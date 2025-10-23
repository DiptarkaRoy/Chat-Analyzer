import pandas as pd


def clean_and_analyze(df: pd.DataFrame) -> pd.DataFrame:

    # System message detection and removing them
    system_keywords = ["image omitted", "Messages and calls are end-to-end encrypted"]

    df = df.loc[
        ~df["Message"].str.contains("|".join(system_keywords), case=False, regex=True)
    ].copy()

    # Response time calculation
    df.loc[:,"Prev Sender"] = df["Sender"].shift(1)
    df.loc[:,"Prev Timestamp"] = df["Timestamp"].shift(1)
    df.loc[:,"Response Time"] = (df["Timestamp"] - df["Prev Timestamp"]).dt.total_seconds()
    df.loc[(df["Sender"] == df["Prev Sender"]), "Response Time"] = None

    return df