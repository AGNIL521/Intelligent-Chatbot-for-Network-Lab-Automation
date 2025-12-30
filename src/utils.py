import zipfile
import io
import os

def create_project_zip(hld_data, lld_data, image_path):
    """
    Creates a ZIP file containing HLD, LLD, and Diagram.
    """
    zip_buffer = io.BytesIO()
    
    with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
        # Add HLD (JSON)
        if hld_data:
            zip_file.writestr("hld_topology.json", hld_data.model_dump_json(indent=2))
            
        # Add LLD (Text Configs)
        if lld_data:
            full_config = ""
            for device_id, config in lld_data.configs.items():
                full_config += f"!!! Device: {config.hostname} !!!\n"
                full_config += "\n".join(config.config_commands)
                full_config += "\n\n"
                
                # Also save individual files
                zip_file.writestr(f"configs/{config.hostname}.cfg", "\n".join(config.config_commands))
            
            zip_file.writestr("full_project_config.txt", full_config)
            
        # Add Diagram
        if image_path and os.path.exists(image_path):
            zip_file.write(image_path, os.path.basename(image_path))
            
    return zip_buffer.getvalue()
