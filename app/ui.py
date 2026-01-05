import streamlit as st
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
from modules.llm_factory.model_factory import ModelFactory

# Load environment variables from project root
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dotenv_path = os.path.join(base_dir, ".env")
load_dotenv(dotenv_path=dotenv_path, override=True)

def init_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "system_message" not in st.session_state:
        st.session_state.system_message = "You are a helpful assistant."

def render_ui():
    st.set_page_config(page_title="LLM Scalability Test", page_icon="🚀", layout="wide")
    
    st.title("🚀 LLM Scalability Test")
    st.markdown("Analyze performance and scalability across different LLM providers.")

    # Sidebar
    with st.sidebar:
        st.header("Configuration")
        
        # Model Selector
        available_models = ModelFactory.list_available_models()
        selected_model_name = st.selectbox("Select Model", available_models)
        
        # System Message
        st.session_state.system_message = st.text_area(
            "System Message", 
            value=st.session_state.system_message,
            help="Define the behavior of the AI"
        )

        # Diagnostics
        st.divider()
        api_key_exists = bool(os.getenv("GOOGLE_API_KEY"))
        if api_key_exists:
            st.success("✅ GOOGLE_API_KEY found")
        else:
            st.error("❌ GOOGLE_API_KEY NOT found")
        
        if st.button("Clear Chat History"):
            st.session_state.messages = []
            st.rerun()

    # Chat Interface
    chat_container = st.container()

    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    # User Input
    if prompt := st.chat_input("How can I help you today?"):
        # Add user message to state
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate LLM Response
        try:
            model = ModelFactory.get_model(selected_model_name)
            
            with st.chat_message("assistant"):
                with st.spinner(f"Generating response using {selected_model_name}..."):
                    response = model.generate_response(
                        prompt=prompt, 
                        system_message=st.session_state.system_message
                    )
                    st.markdown(response)
                    st.session_state.messages.append({"role": "assistant", "content": response})
        except Exception as e:
            st.error(f"Error: {str(e)}")

if __name__ == "__main__":
    init_session_state()
    render_ui()
