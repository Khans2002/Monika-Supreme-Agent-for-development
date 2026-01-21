import os
import json
import re

class ProjectArchitect:
    def __init__(self, knowledge_path="knowledge/blueprints/project_structures.json"):
        self.knowledge_path = knowledge_path
        self.blueprints = self.load_blueprints()

    def load_blueprints(self):
        """Loads the structural knowledge base."""
        if not os.path.exists(self.knowledge_path):
            print(f"❌ Error: Knowledge base not found at {self.knowledge_path}")
            return {}
        try:
            with open(self.knowledge_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return data.get("blueprints", {})
        except Exception as e:
            print(f"❌ Error loading blueprints: {e}")
            return {}

    def detect_project_type(self, requirements):
        """
        Intelligently guesses the project type from requirements strings.
        (Future: Use LLM for this. Current: Heuristic Keywords)
        """
        req_lower = requirements.lower()
        if "python" in req_lower or "pip" in req_lower or "script" in req_lower:
             if "tool" in req_lower or "simple" in req_lower:
                 return "simple_tool"
             return "python_pro"
        if "web" in req_lower or "html" in req_lower or "css" in req_lower or "site" in req_lower:
            return "web_modern"
        
        # Default fallback
        return "simple_tool"

    def scaffold_project(self, project_name, type_key=None, target_dir="."):
        """
        The Core Automation Logic: Builds the entire project structure.
        """
        print(f"🏗️  Architecting Project: {project_name}...")
        
        # 1. Determine Blueprint
        if not type_key:
            # If not specified, we need a way to pass requirements. 
            # For now default to web if not provided, or detect if we had arguments.
            # (In integration, we will pass requirements).
            type_key = "web_modern" 
        
        blueprint = self.blueprints.get(type_key)
        if not blueprint:
            print(f"❌ Unknown Project Type: {type_key}")
            return False

        print(f"📋 Blueprint Selected: {blueprint['description']}")
        
        project_root = os.path.join(target_dir, project_name)
        
        # 2. Create Directory Structure
        if os.path.exists(project_root):
             print(f"⚠️  Warning: Folder '{project_name}' already exists.")
             # Proceeding carefully, or we could return False. 
             # For builder mode, we usually assume we can write into it.
        
        os.makedirs(project_root, exist_ok=True)
        
        # Create Subdirectories
        for relative_path in blueprint.get("structure", []):
            full_path = os.path.join(project_root, relative_path)
            os.makedirs(full_path, exist_ok=True)
            
        # 3. Write Files (With Template Logic)
        project_clean_name = project_name.lower().replace(" ", "_").replace("-", "_")
        
        for file_path_tmpl, content_tmpl in blueprint.get("files", {}).items():
            # Replace Variables in File Paths (e.g., src/{{ProjectCleanName}}/__init__.py)
            rel_path = file_path_tmpl.replace("{{ProjectCleanName}}", project_clean_name)
            
            full_file_path = os.path.join(project_root, rel_path)
            
            # Ensure parent dir exists (for file keys that define deep paths)
            os.makedirs(os.path.dirname(full_file_path), exist_ok=True)
            
            # Replace Variables in Content
            content = content_tmpl.replace("{{ProjectName}}", project_name)
            content = content.replace("{{ProjectCleanName}}", project_clean_name)
            
            with open(full_file_path, 'w', encoding='utf-8') as f:
                f.write(content)
                
        print(f"✅ Project '{project_name}' constructed successfully at {project_root}")
        print(f"   Structure: {len(blueprint.get('structure', []))} folders, {len(blueprint.get('files', []))} files created.")
        return True

if __name__ == "__main__":
    # Test Run
    architect = ProjectArchitect()
    architect.scaffold_project("Test_Web_App", "web_modern")
