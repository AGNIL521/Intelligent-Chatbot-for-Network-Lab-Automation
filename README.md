# Intelligent Chatbot for Network Lab Automation

![Network Automation](https://img.shields.io/badge/Network-Automation-blue.svg) ![AI Powered](https://img.shields.io/badge/AI-Powered-green.svg) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B.svg) ![LangChain](https://img.shields.io/badge/LangChain-white.svg)

A powerful, comprehensive AI-driven assistant designed to help students, instructors, and network engineers design, visualize, and configure network topologies through natural language.

---

## 📖 Table of Contents
- [Overview](#-overview)
- [Key Features](#-key-features)
- [System Architecture](#-system-architecture)
- [Directory Structure](#-directory-structure)
- [Prerequisites](#-prerequisites)
- [Installation Guide](#-installation-guide)
- [Configuration](#-configuration)
- [Usage Guide](#-usage-guide)
- [Troubleshooting](#-troubleshooting)

---

## 🚀 Overview

This project bridges the gap between **Networking**, **Automation**, and **Conversational AI**. Traditionally, setting up a network lab requires knowledge of topology design, specific CLI syntax for various vendors, and manual configuration of each device.

**This Chatbot automates the entire process:**
1.  **User Input**: You describe the network naturally (e.g., *"I need a network with 3 routers in a ring topology using OSPF area 0"*).
2.  **AI Analysis**: The system understands your intent, identifies the devices, connections, and protocols required.
3.  **Visual Design (HLD)**: It instantly draws a professional network diagram.
4.  **Configuration (LLD)**: It generates valid, deployable Cisco IOS configurations for every device.
5.  **Education**: It explains *why* certain configurations were chosen, making it a perfect teaching tool.

---

## ✨ Key Features

*   **🧠 Natural Language Understanding**: Powered by **OpenAI GPT-4o** or **Ollama (Llama3/Qwen2)** to interpret complex network engineering requests.
*   **🎯 Intent Classification**: Automatically detects if you want to create a topology, learn a concept, or just chat.
*   **📊 Automated Visualization**: Uses **Diagrams as Code** to render network maps dynamically (PNG format).
*   **⚙️ Advanced Configuration Generation**:
    *   **Routing**: OSPF, BGP, EIGRP.
    *   **Switching**: VLANs, Trunks, Access Ports, Router-on-a-Stick.
    *   **Addressing**: Intelligent IPv4 subnetting.
*   **💾 Project Export**: Download your entire lab (JSON HLD, Text Configs, and Diagram) as a single ZIP file.
*   **🏫 Pedagogical Context**: Acts as a tutor, explaining concepts like "Why use OSPF Area 0?" or "What is a Trunk port?".

---

## 🏗️ System Architecture

The application follows a modular architecture separating the UI, AI Logic, and Network Engineering components.

```mermaid
graph TD
    User[User Request] --> UI[Streamlit Frontend]
    UI --> Intent[Intent Classifier (LangChain)]
    
    Intent -->|Create Topology| HLD[HLD Generator]
    Intent -->|Explain Concept| Chat[Chat Handler]
    
    subgraph "AI Core"
        Intent
        HLD
        Chat
        LLM[(LLM: OpenAI / Ollama)]
    end
    
    HLD -->|Topology Data| Visualizer[Diagram Visualizer]
    HLD -->|Topology Data| LLD[LLD Config Generator]
    
    Visualizer -->|PNG Image| UI
    LLD -->|IOS Configs| UI
    Chat -->|Explanation| UI
    
    UI -->|Export| ZIP[Project ZIP File]
```

### Logic Flow
1.  **Input Processing**: The user's prompt is sent to the `Intent Classifier`.
2.  **Structured Extraction**: If a topology is requested, `HLD Generator` creates a Pydantic model (`UserIntent`) containing devices, links, and protocols.
3.  **Visualization**: The `visualizer.py` module converts this model into a Graphviz diagram.
4.  **Config Generation**: The `generator.py` module uses the LLM to write specific CLI commands based on the HLD constraints.

---

## 📂 Directory Structure

```text
Intelligent-Chatbot-for-Network-Lab-Automation/
├── data/                      # Output directory for generated images/json
├── src/
│   ├── ai/
│   │   ├── chat_handler.py    # Logic for general chat & explanations
│   │   ├── hld_generator.py   # Logic for High-Level Design (Topology)
│   │   ├── intent_classifier.py # Logic for detecting user intent
│   │   ├── llm_factory.py     # Factory to switch between OpenAI/Ollama
│   │   └── models.py          # Pydantic data models (Schemas)
│   ├── network/
│   │   ├── generator.py       # LLD (Configuration) Generator
│   │   ├── lld_models.py      # Data models for device configs
│   │   └── visualizer.py      # Diagram generation logic
│   ├── app.py                 # Main Streamlit Application Entry Point
│   └── utils.py               # Helper functions (ZIP export, etc.)
├── .env                       # Environment variables (API Keys)
├── .gitignore
├── ARCHITECTURE.md            # Original architectural proposal
├── README.md                  # This documentation
└── requirements.txt           # Python dependencies
```

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

1.  **Python 3.10+**: [Download Python](https://www.python.org/downloads/)
2.  **Graphviz**: **Crucial** for generating diagrams.
    *   **Standard Install (Admin)**: [Download Installer](https://graphviz.org/download/). **Select "Add to PATH" during install.**
    *   **Non-Admin Install (Scoop)**:
        ```powershell
        irm get.scoop.sh | iex
        scoop install graphviz
        ```
    *   **Linux**: `sudo apt-get install graphviz`
    *   **Mac**: `brew install graphviz`
3.  **Git**: [Download Git](https://git-scm.com/downloads)

---

## 📥 Installation Guide

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/AGNIL521/Intelligent-Chatbot-for-Network-Lab-Automation.git
    cd Intelligent-Chatbot-for-Network-Lab-Automation
    ```

2.  **Create a Virtual Environment**
    Isolate dependencies to prevent conflicts.
    ```bash
    # Windows
    python -m venv venv
    .\venv\Scripts\activate

    # Linux/Mac
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Python Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

---

## ⚙️ Configuration

You can choose between **Cloud** (OpenAI) or **Local** (Ollama) AI models.

### Option A: Using OpenAI (Cloud)
*Best for accuracy and complex reasoning.*
1.  Create a `.env` file in the project root.
2.  Add your API key:
    ```ini
    OPENAI_API_KEY=sk-your-actual-api-key-here
    ```
    *(Alternatively, you can enter this key in the App UI sidebar)*

### Option B: Using Ollama (Local/Free)
*Best for offline use and privacy.*
1.  **Download Ollama**: [ollama.com](https://ollama.com)
2.  **Pull a Model**: Open your terminal and run:
    ```bash
    ollama pull llama3
    # OR for faster performance on laptops:
    ollama pull qwen2:1.5b
    ```
3.  Ensure Ollama is running (`ollama serve`).

---

## 🎮 Usage Guide

### 1. Launch the App
Run the following command in your terminal:
```bash
streamlit run src/app.py
```
The application will open in your browser at `http://localhost:8501`.

### 2. Sidebar Settings
*   **Model Provider**: Switch between OpenAI and Ollama.
*   **Features**: Toggle "Generate Diagrams", "Generate Configs", or "Show Context" as needed.
*   **Project Export**: After generating a topology, a **"Download Project (ZIP)"** button appears here.

### 3. Example Prompts

#### **Scenario A: Basic Routing**
> *"Create a network with 3 routers connected in a mesh. Configure OSPF area 0."*

#### **Scenario B: Switching & VLANs**
> *"Design a topology with 1 router and 2 switches. Switch 1 should have VLAN 10 and Switch 2 should have VLAN 20. Configure the router for inter-VLAN routing."*

#### **Scenario C: Learning**
> *"Explain what BGP is and why we need it in this topology."*

---

## ❓ Troubleshooting

### **1. "Graphviz executable not found"**
*   **Cause**: Graphviz is not installed or not in your system PATH.
*   **Fix**: 
    *   If you have Admin rights: Reinstall Graphviz and check **"Add to PATH for all users"**.
    *   If no Admin rights: Use Scoop (`scoop install graphviz`).
    *   **Restart your terminal/IDE** after installing.

### **2. "Ollama connection failed"**
*   **Cause**: Ollama service is not running.
*   **Fix**: Open a separate terminal and run `ollama serve`. Ensure `http://localhost:11434` is accessible.

### **3. "Slow response times"**
*   **Cause**: Large LLM models (like Llama3) running on CPU.
*   **Fix**: Switch to a smaller model in the Sidebar (e.g., `qwen2:1.5b` or `phi3`) or use OpenAI.

---

## 🤝 Contributing

Contributions are welcome! Please fork the repository and submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.
