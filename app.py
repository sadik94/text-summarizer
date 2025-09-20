import streamlit as st
import nltk
import heapq
import re
import sys
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

# Configure Streamlit page
st.set_page_config(
    page_title="Text Summarizer",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Download NLTK data files with error handling
@st.cache_data
def download_nltk_data():
    """Download required NLTK data files"""
    try:
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        return True
    except Exception as e:
        st.error(f"Error downloading NLTK data: {e}")
        return False

# Initialize NLTK data
if not download_nltk_data():
    st.stop()

@st.cache_data
def summarize_text(text, summary_length=3, method='frequency'):
    """
    Summarize text using frequency-based scoring
    
    Args:
        text (str): Input text to summarize
        summary_length (int): Number of sentences in summary
        method (str): Summarization method ('frequency' or 'position')
    
    Returns:
        str: Summarized text
    """
    try:
        # Clean text
        text = re.sub(r'\s+', ' ', text.strip())
        text = re.sub(r'\[[0-9]*\]', ' ', text)
        text = re.sub(r'[^\w\s.]', ' ', text)
        
        # Tokenize sentences
        sentences = sent_tokenize(text)
        
        if len(sentences) <= summary_length:
            return text
        
        # Get stop words
        stop_words = set(stopwords.words("english"))
        
        # Calculate word frequencies
        word_frequencies = {}
        for word in word_tokenize(text.lower()):
            if word.isalpha() and word not in stop_words and len(word) > 2:
                word_frequencies[word] = word_frequencies.get(word, 0) + 1
        
        if not word_frequencies:
            return sentences[0] if sentences else ""
        
        # Normalize frequencies
        max_freq = max(word_frequencies.values())
        for word in word_frequencies:
            word_frequencies[word] /= max_freq
        
        # Score sentences
        sentence_scores = {}
        for i, sent in enumerate(sentences):
            score = 0
            word_count = 0
            
            for word in word_tokenize(sent.lower()):
                if word.isalpha() and len(word) > 2:
                    word_count += 1
                    if word in word_frequencies:
                        score += word_frequencies[word]
            
            if word_count > 0:
                # Average score per word
                score = score / word_count
                
                # Position bonus (sentences at beginning and end are often important)
                position_bonus = 1.0
                if method == 'position':
                    if i < len(sentences) * 0.3 or i > len(sentences) * 0.7:
                        position_bonus = 1.2
                
                # Length penalty for very long sentences
                length_penalty = 1.0
                if len(sent.split()) > 25:
                    length_penalty = 0.8
                
                sentence_scores[sent] = score * position_bonus * length_penalty
        
        # Get top sentences
        if not sentence_scores:
            return sentences[0] if sentences else ""
            
        summary_sentences = heapq.nlargest(summary_length, sentence_scores, key=sentence_scores.get)
        
        # Maintain original order
        summary_sentences = [sent for sent in sentences if sent in summary_sentences]
        
        return ' '.join(summary_sentences)
        
    except Exception as e:
        st.error(f"Error in summarization: {e}")
        return "Error occurred during summarization."

# Main app interface
def main():
    # Header
    st.title("📝 Text Summarizer")
    st.markdown("Transform long texts into concise summaries using advanced NLP techniques.")
    
    # Sidebar for options
    with st.sidebar:
        st.header("⚙️ Settings")
        
        # Summary length
        summary_length = st.slider(
            "Number of sentences in summary:", 
            min_value=1, 
            max_value=10, 
            value=3,
            help="Choose how many sentences should be in your summary"
        )
        
        # Summarization method
        method = st.selectbox(
            "Summarization method:",
            ["frequency", "position"],
            help="Frequency: Based on word importance. Position: Considers sentence position."
        )
        
        # Text statistics
        if 'text_input' in st.session_state and st.session_state.text_input:
            sentences = sent_tokenize(st.session_state.text_input)
            words = word_tokenize(st.session_state.text_input)
            st.metric("Original text", f"{len(sentences)} sentences, {len(words)} words")
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📄 Input Text")
        text_input = st.text_area(
            "Enter or paste your text here:",
            height=300,
            placeholder="Paste your text here and it will be summarized automatically...",
            key="text_input"
        )
        
        # File upload option
        uploaded_file = st.file_uploader(
            "Or upload a text file:",
            type=['txt'],
            help="Upload a .txt file to summarize its contents"
        )
        
        if uploaded_file is not None:
            try:
                text_input = uploaded_file.read().decode("utf-8")
                st.session_state.text_input = text_input
                st.success("File uploaded successfully!")
            except Exception as e:
                st.error(f"Error reading file: {e}")
    
    with col2:
        st.subheader("📋 Summary")
        
        if text_input and text_input.strip():
            # Auto-summarize when text is entered
            with st.spinner("Generating summary..."):
                summary = summarize_text(text_input, summary_length, method)
            
            if summary and summary != "Error occurred during summarization.":
                st.success("✅ Summary generated successfully!")
                st.write(summary)
                
                # Summary statistics
                summary_sentences = sent_tokenize(summary)
                summary_words = word_tokenize(summary)
                original_sentences = sent_tokenize(text_input)
                original_words = word_tokenize(text_input)
                
                col2_1, col2_2, col2_3 = st.columns(3)
                with col2_1:
                    st.metric("Sentences", f"{len(summary_sentences)}/{len(original_sentences)}")
                with col2_2:
                    st.metric("Words", f"{len(summary_words)}/{len(original_words)}")
                with col2_3:
                    compression = len(summary_words) / len(original_words) * 100 if len(original_words) > 0 else 0
                    st.metric("Compression", f"{compression:.1f}%")
                
                # Download option
                st.download_button(
                    label="📥 Download Summary",
                    data=summary,
                    file_name="summary.txt",
                    mime="text/plain"
                )
            else:
                st.error("Failed to generate summary. Please try again.")
        else:
            st.info("👆 Enter some text in the left panel to see your summary here.")
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666; font-size: 0.8em;'>
        Built with Streamlit & NLTK | Text Summarization using Frequency-based Algorithm
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
