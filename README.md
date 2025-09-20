# Financial Data Extraction App

This application extracts key financial metrics (Revenue and EPS, both actual and expected) from a user-provided financial news paragraph using an LLM (Groq's Llama-3 model via LangChain). Results are displayed in a table using Streamlit.

## Features
- Extracts revenue and EPS (actual & expected) from financial text
- Uses LangChain and Groq LLM for extraction
- Interactive Streamlit web interface

## Requirements
- Python 3.9+
- Packages: streamlit, pandas, langchain-groq, langchain-core, python-dotenv

## Setup & Run
1. **Clone the repository:**
   ```
   git clone <your-repo-url>
   cd Financial-Data-Extraction-App
   ```
2. **Install dependencies:**
   ```
   pip install -r requirements.txt
   ```
3. **Set up environment variables:**
    Create a `.env` file with your Groq API key:
     ```
     GROQ_API_KEY=your_groq_api_key_here
     ```
4. **Run the app:**
   ```
   streamlit run main.py
   ```

## Usage
- Enter a financial news paragraph in the text area.
- Click "Extract" to view extracted metrics in a table.

## File Structure
- `main.py`: Streamlit UI and app logic
- `data_extractor.py`: LLM-based extraction logic
- `requirements.txt`: Python dependencies

## Notes
- The extraction uses Groq's Llama-3 model via LangChain. You must have a valid API key.
- For best results, use clear financial paragraphs mentioning revenue and EPS.
