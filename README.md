# StudyBuddy AI

StudyBuddy AI is a Retrieval-Augmented Generation (RAG) application built with Python, LlamaIndex, Streamlit, and Gemini 2.5 Flash. It allows you to upload your study materials (PDF, TXT, DOCX) and instantly quiz an AI about them.

## Features
- Upload documents directly via the web interface.
- Local vector storage to save API costs and indexing time.
- Powered by Gemini 2.5 Flash for fast, accurate context retrieval.
- Clean, interactive UI built with Streamlit.

## Installation
1. Clone this repository to your local machine.
2. Install the required dependencies using pip:
   pip install llama-index streamlit llama-index-llms-gemini llama-index-embeddings-gemini
3. Set your Google API key as an environment variable in your terminal:
   export GOOGLE_API_KEY="your-api-key-here"

## Usage
1. Open your terminal and navigate to the project folder.
2. Run the application:
   streamlit run app.py
3. Open the local URL provided by Streamlit in your web browser.
4. Upload your files via the sidebar, click Build/Update Knowledge Base, and start chatting.