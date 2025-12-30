# Intelligent Chatbot for Network Lab Automation - Architecture & Technical Stack

## Project Overview
**Goal**: Develop an intelligent chatbot that assists students and engineers in designing network architectures (HLD/LLD), generating device configurations (Routers, Switches, Firewalls), and deploying them in a lab environment.
**Key Features**:
- Natural Language Interface for network design.
- Automated HLD/LLD diagram generation.
- Configuration generation (Cisco IOS, etc.).
- Educational context (explanations of protocols used).
- Lab deployment automation.

## Technical Stack Proposal

### 1. Frontend & User Interface
*   **Streamlit**: Chosen for its speed in building data apps and ability to render text, chat interfaces, and images (diagrams) easily using Python.
    *   *Alternative*: Chainlit (if a pure chat interface is preferred over a dashboard style).

### 2. AI & Orchestration Layer
*   **LangChain**: Framework for managing LLM interactions, prompt templates, and memory (chat history).
*   **LLM Model**: OpenAI **GPT-4o** (recommended for high reasoning capability in network logic) or **Claude 3.5 Sonnet**.
*   **Prompt Engineering**: Structured prompts to force output in JSON/YAML for programmatic handling of topologies.

### 3. Network Automation & Logic
*   **Nornir**: A pure Python automation framework. It provides concurrency and inventory management.
*   **Netmiko**: Handles the low-level SSH connections to network devices.
*   **Nornir_Netmiko**: The plugin connecting Nornir and Netmiko.
*   **Diagrams (Python Library)**: "Diagrams as Code" to generate HLD images from the LLM-derived topology data.

### 4. Infrastructure / Lab Environment
*   **GNS3 or EVE-NG**: The target lab environments.
*   **GNS3 API**: For programmatic control (starting/stopping nodes, linking interfaces).

## Logic Flow: From Request to Configuration

### Step 1: User Intent & Entity Extraction
**Input**: "Build a network with 3 routers connected in a ring using OSPF Area 0."

1.  **Ingest**: Streamlit captures user input.
2.  **Process (LangChain)**:
    *   Identify Intent: `create_topology`.
    *   Extract Entities: `device_count=3`, `device_type=router`, `topology=ring`, `protocol=OSPF`, `area=0`.

### Step 2: Intermediate Representation (IR)
The LLM is prompted to output a structured JSON representing the High-Level Design (HLD).

```json
{
  "topology_name": "OSPF Ring",
  "devices": [
    {"name": "R1", "type": "router"},
    {"name": "R2", "type": "router"},
    {"name": "R3", "type": "router"}
  ],
  "links": [
    {"source": "R1", "target": "R2"},
    {"source": "R2", "target": "R3"},
    {"source": "R3", "target": "R1"}
  ],
  "protocols": {
    "ospf": {"process_id": 1, "area": 0}
  }
}
```

### Step 3: HLD Generation & Pedagogical Context
1.  **Visualization**: The `diagrams` library reads the JSON and renders `topology.png`.
2.  **Explanation**: The LLM generates a brief explanation of *why* a ring topology was chosen and how OSPF Area 0 works in this context for the student.

### Step 4: Configuration Generation (LLD)
The LLM (or a Jinja2 templating engine driven by LLM variables) generates specific config commands.

*   *R1 Config*: `router ospf 1`, `network 10.0.12.0 0.0.0.3 area 0`, etc.

### Step 5: Lab Deployment (Automation)
1.  **Inventory Creation**: A dynamic `hosts.yaml` is created for Nornir.
2.  **Deployment**:
    *   Nornir initializes connections to the Lab devices (assumes IP reachability or console access).
    *   `nornir_netmiko.tasks.net_config` pushes the generated commands.
3.  **Verification**:
    *   Nornir runs `show ip ospf neighbor` to verify adjacency.
    *   Chatbot reports success/failure to the user.

## Directory Structure
```
.
├── src/
│   ├── app.py                 # Main Streamlit App
│   ├── ai/
│   │   ├── chains.py          # LangChain logic
│   │   └── prompts.py         # Prompt templates
│   ├── network/
│   │   ├── generator.py       # Config generation logic
│   │   ├── visualizer.py      # Diagram generation
│   │   └── automation.py      # Nornir tasks
│   └── utils/
│       └── config_parser.py
├── data/                      # Storing generated configs/images
├── inventory/                 # Nornir inventory files
├── requirements.txt
└── README.md
```
