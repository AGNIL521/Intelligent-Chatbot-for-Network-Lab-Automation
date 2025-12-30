import streamlit as st
import os
import sys
import time

# Add the project root to the python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Add local Graphviz to PATH (if available)
graphviz_bin = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'external_tools', 'graphviz', 'Graphviz-12.2.1-win64', 'bin'))
if os.path.exists(graphviz_bin):
    os.environ["PATH"] += os.pathsep + graphviz_bin

from dotenv import load_dotenv
from src.ai.intent_classifier import classify_user_input
from src.ai.models import IntentType
from src.ai.hld_generator import generate_hld
from src.network.visualizer import generate_topology_diagram
from src.network.generator import generate_lld
from src.ai.chat_handler import generate_chat_response
from src.utils import create_project_zip

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Network Lab Architect", page_icon="🤖", layout="wide")

st.title("🤖 Intelligent Chatbot for Network Lab Automation")

# Sidebar for settings
with st.sidebar:
    st.header("Settings")
    
    provider = st.selectbox("Model Provider", ["OpenAI", "Ollama"])
    
    llm_config = {"provider": provider}
    
    if provider == "OpenAI":
        api_key = st.text_input("OpenAI API Key", type="password")
        if not api_key:
            api_key = os.getenv("OPENAI_API_KEY")
        llm_config["api_key"] = api_key
        llm_config["model"] = "gpt-4o" # Default for OpenAI
    else:
        ollama_base_url = st.text_input("Ollama Base URL", value="http://localhost:11434")
        ollama_model = st.text_input("Ollama Model", value="llama3")
        llm_config["base_url"] = ollama_base_url
        llm_config["model"] = ollama_model
        
        st.info("💡 **Tip:** If inference is slow, try smaller models like `phi3`, `qwen2:1.5b`, or `tinyllama`.")
    
    st.markdown("---")
    st.markdown("### Features")
    generate_diagrams = st.checkbox("Generate Diagrams", value=True)
    generate_configs = st.checkbox("Generate LLD Configs", value=True)
    show_context = st.checkbox("Show Pedagogical Context", value=True)

    if "current_project" in st.session_state:
        st.markdown("---")
        st.markdown("### 📂 Project Export")
        st.download_button(
            label="Download Project (ZIP)",
            data=st.session_state["current_project"],
            file_name="network_project.zip",
            mime="application/zip"
        )

# Chat interface
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        # If there's an image associated with this message, display it
        if "image" in message:
            st.image(message["image"])

# Chat input
if prompt := st.chat_input("Describe the network topology you want to create..."):
    # Add user message to state
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI response logic
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # Validation
        if provider == "OpenAI" and not llm_config.get("api_key"):
            error_msg = "Please provide an OpenAI API Key in the sidebar settings."
            message_placeholder.error(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})
        else:
            try:
                start_total = time.time()
                
                # 1. Classify Intent
                with st.status("Analyzing request...", expanded=True) as status:
                    st.write("🧠 Classifying intent...")
                    start_intent = time.time()
                    intent_data = classify_user_input(prompt, llm_config)
                    st.write(f"✅ Intent detected: `{intent_data.intent_type.value}` ({time.time() - start_intent:.2f}s)")
                
                    response_text = f"**Detected Intent:** `{intent_data.intent_type.value}`\n\n"
                    response_text += f"**Reasoning:** {intent_data.reasoning}\n\n"
                    
                    # 2. Handle Topology Generation
                    image_path = None
                    if intent_data.intent_type == IntentType.CREATE_TOPOLOGY:
                        st.write("🏗️ Designing High-Level Topology (HLD)...")
                        start_hld = time.time()
                        hld_topology = generate_hld(intent_data, llm_config)
                        st.write(f"✅ Topology designed with {len(hld_topology.nodes)} nodes ({time.time() - start_hld:.2f}s)")
                        
                        response_text += f"### High Level Design (HLD)\n{hld_topology.summary}\n\n"
                        
                        # Generate Diagram
                        if generate_diagrams:
                            st.write("🎨 Drawing network diagram...")
                            image_path = generate_topology_diagram(hld_topology)
                            if image_path is None:
                                st.warning("Graphviz executable (dot) not found. Diagram generation skipped.")
                                response_text += "\n\n> ⚠️ **Note:** Network diagram could not be generated because Graphviz is not installed or not in PATH."
                        
                        # Generate LLD
                        if generate_configs:
                            st.write("⚙️ Generating Low-Level Configs (LLD)...")
                            start_lld = time.time()
                            lld_data = generate_lld(hld_topology, intent_data.protocols, llm_config)
                            st.write(f"✅ Configs generated ({time.time() - start_lld:.2f}s)")
                            
                            response_text += "### Low Level Design (LLD)\n"
                            for device_id, config in lld_data.configs.items():
                                response_text += f"#### {config.hostname}\n```bash\n"
                                for cmd in config.config_commands:
                                    response_text += f"{cmd}\n"
                                response_text += "```\n"

                        # Create Project ZIP
                        try:
                            project_zip = create_project_zip(hld_topology, lld_data if generate_configs else None, image_path)
                            st.session_state["current_project"] = project_zip
                        except Exception as e:
                            print(f"Error creating zip: {e}")

                    elif intent_data.intent_type in [IntentType.EXPLAIN_CONCEPT, IntentType.GENERAL_CHAT]:
                        st.write("🤔 Generating explanation...")
                        start_chat = time.time()
                        chat_response = generate_chat_response(prompt, intent_data, llm_config)
                        st.write(f"✅ Explanation generated ({time.time() - start_chat:.2f}s)")
                        
                        response_text += f"\n\n{chat_response}"
                    
                    status.update(label=f"Completed in {time.time() - start_total:.2f}s", state="complete", expanded=False)
                
                # Update UI
                message_placeholder.markdown(response_text)
                if image_path and os.path.exists(image_path):
                    st.image(image_path)
                
                # Save to history
                msg_data = {"role": "assistant", "content": response_text}
                if image_path:
                    msg_data["image"] = image_path
                st.session_state.messages.append(msg_data)
                
            except Exception as e:
                error_msg = f"An error occurred: {str(e)}"
                message_placeholder.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
