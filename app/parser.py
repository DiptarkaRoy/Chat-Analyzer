import zipfile
import os
import re
from datetime import datetime
import pandas as pd


def unzip_chat(zip_filename="Sample Chat.zip", text_filename="Chat.txt"):

    with zipfile.ZipFile(zip_filename, "r") as zip_ref:
        # Get the original file name inside the zip
        extracted_file_name = zip_ref.namelist()[0]

        # Extract the file
        zip_ref.extract(extracted_file_name)

        # Rename the file to the desired text file name
        os.replace(extracted_file_name, text_filename)

    # Print success message
    print(f"File unzipped successfully as: {text_filename}")

    return text_filename


def parse_chat(text_file):
    pattern = re.compile(
        r"^\[(\d{2}/\d{2}/\d{2}), (\d{1,2}:\d{2}:\d{2}\s?[APM]{2})\] (.*?): (.*)"
    )
    messages = []
    with open(text_file, "r", encoding="utf-8") as file:
        for line in file:
            match = pattern.match(line.strip())
            if match:
                date, time, sender, message = match.groups()
                try:
                    timestamp = datetime.strptime(
                        f"{date} {time}", "%d/%m/%y %I:%M:%S %p"
                    )
                except ValueError:
                    # fallback if format changes
                    timestamp = datetime.strptime(
                        f"{date} {time}", "%d-%m-%y %I:%M:%S %p"
                    )

                messages.append([timestamp, sender, message])

    df = pd.DataFrame(messages, columns=["Timestamp", "Sender", "Message"])
    return df
