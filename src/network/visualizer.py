from diagrams import Diagram, Cluster
from diagrams.generic.network import Router, Switch, Firewall
from src.ai.hld_models import HLDTopology
import os

def generate_topology_diagram(topology: HLDTopology, output_filename="topology"):
    """
    Generates a PNG diagram from the HLDTopology object.
    Returns the path to the generated image.
    """
    # Ensure data directory exists
    output_dir = "data"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    output_path = os.path.join(output_dir, output_filename)
    
    # Map device types to Diagram nodes
    node_map = {}
    
    try:
        # Create diagram without showing it immediately (show=False)
        with Diagram("Network Topology", show=False, filename=output_path, direction="LR"):
            
            # Create Nodes
            for node in topology.nodes:
                label = node.label
                
                if "router" in node.type.lower():
                    node_map[node.id] = Router(label)
                elif "switch" in node.type.lower():
                    node_map[node.id] = Switch(label)
                elif "firewall" in node.type.lower():
                    node_map[node.id] = Firewall(label)
                else:
                    node_map[node.id] = Router(label) # Default
            
            # Create Links
            for link in topology.links:
                if link.source in node_map and link.target in node_map:
                    node_map[link.source] >> node_map[link.target]
                    
        return f"{output_path}.png"
        
    except Exception as e:
        print(f"Error generating diagram: {e}")
        return None
