import os
import streamlit as st
from llama_index.core import (
    VectorStoreIndex, 
    SimpleDirectoryReader, 
    StorageContext, 
    load_index_from_storage,
    Settings
)
from llama_index.llms.gemini import Gemini
from llama_index.embeddings.gemini import GeminiEmbedding

# 1. Setup Page Configurations and API Key
st.set_page_config(page_title="StudyBuddy AI", page_icon="📚", layout="centered")
st.title("📚 StudyBuddy AI: Chat with your Notes")

# Set your specific Gemini API Key
# Replace the hardcoded key line with this:
GEMINI_API_KEY = os.environ.get("GOOGLE_API_KEY")
os.environ["GOOGLE_API_KEY"] = GEMINI_API_KEY

# Configure LlamaIndex to use Gemini 2.5 Flash and Google Embeddings
Settings.llm = Gemini(model="models/gemini-2.5-flash", api_key=GEMINI_API_KEY)
Settings.embed_model = GeminiEmbedding(model_name="models/embedding-001", api_key=GEMINI_API_KEY)

STORAGE_DIR = "./storage"
DATA_DIR = "./data"

# Ensure our local directories exist
os.makedirs(DATA_DIR, exist_ok=True)

# 2. Sidebar File Uploader
with st.sidebar:
    st.header("Upload Materials")
    uploaded_file = st.file_uploader("Upload a PDF, TXT, or DOCX", type=["pdf", "txt", "docx"])
    
    if uploaded_file is not None:
        # Save the uploaded file to the local data directory
        filepath = os.path.join(DATA_DIR, uploaded_file.name)
        with open(filepath, "wb") as f:
            f.write(uploaded_file.getbuffer())
        st.success(f"Saved {uploaded_file.name} successfully!")
        
        # Trigger an index rebuild when a new file arrives
        if st.button("Build/Update Knowledge Base"):
            with st.spinner("Processing document and generating embeddings..."):
                documents = SimpleDirectoryReader(DATA_DIR).load_data()
                index = VectorStoreIndex.from_documents(documents)
                # Persist index to disk
                index.storage_context.persist(persist_dir=STORAGE_DIR)
                st.success("Knowledge Base Ready!")

# 3. Core RAG Loading Logic
def initialize_query_engine():
    # If the storage directory exists, load the existing index (saves time & API costs)
    if os.path.exists(STORAGE_DIR) and os.listdir(STORAGE_DIR):
        storage_context = StorageContext.from_defaults(persist_dir=STORAGE_DIR)
        index = load_index_from_storage(storage_context)
        return index.as_query_engine()
    return None

query_engine = initialize_query_engine()

# 4. Chat Interface
st.divider()
if query_engine is None:
    st.info("👈 Please upload a document and click 'Build Knowledge Base' in the sidebar to start chatting.")
else:
    user_query = st.text_input("Ask a question about your documents:")
    if user_query:
        with st.spinner("Searching documents and generating answer..."):
            response = query_engine.query(user_query)
            st.markdown("### 🤖 Answer:")
            st.write(str(response))