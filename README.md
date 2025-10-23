# WhatsApp Chat Analyzer

A modular Python project to parse, analyze, and visualize WhatsApp chat data — including response times and sentiment analysis.

## Prepare
1. Extract the WhatsApp chat using export chat.
2. Put the generated zip file into the project root.
   
## Setup
1. Extract your `.zip` chat file into the project root.
2. Install dependencies: `pip install -r requirements.txt`.
3. Run the analysis: `python run main.py`.

## Modules
- parser.py: Extracts and parses chat text.
- analyzer.py: Cleans and computes response metrics.
- sentiment.py: Performs sentiment evaluation.
- visualizer.py: Plots histograms.
