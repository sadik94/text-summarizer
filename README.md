# Text Summarizer App

A powerful Streamlit-based text summarization application that uses Natural Language Processing (NLP) to create concise summaries from long texts.

## Features

- **Automatic Summarization**: Generate summaries with customizable length (1-10 sentences)
- **Multiple Methods**: Choose between frequency-based and position-based summarization
- **File Upload**: Upload `.txt` files for summarization
- **Real-time Statistics**: View compression ratios and text metrics
- **Download Summaries**: Export your summaries as text files
- **Modern UI**: Clean, responsive interface with sidebar controls

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the application:
   ```bash
   streamlit run app.py
   ```

2. Open your browser and navigate to the provided local URL (usually `http://localhost:8501`)

3. Use the application:
   - Enter text in the left panel or upload a text file
   - Adjust settings in the sidebar (summary length, method)
   - View your summary in the right panel
   - Download the summary if needed

## How It Works

The application uses NLTK (Natural Language Toolkit) for text processing:

1. **Text Preprocessing**: Cleans and tokenizes the input text
2. **Word Frequency Analysis**: Calculates the importance of words based on frequency
3. **Sentence Scoring**: Scores sentences based on word importance, position, and length
4. **Summary Generation**: Selects the most important sentences and maintains original order

## Summarization Methods

- **Frequency-based**: Ranks sentences by the frequency and importance of their words
- **Position-based**: Gives bonus points to sentences at the beginning and end of the text

## Dependencies

- `streamlit`: Web application framework
- `nltk`: Natural language processing toolkit

## Troubleshooting

If you encounter the "missing ScriptRunContext" warnings, they can usually be ignored when running the app with `streamlit run`. These warnings don't affect the functionality of the application.

For any issues with NLTK data downloads, the app will automatically handle the download process on first run.
