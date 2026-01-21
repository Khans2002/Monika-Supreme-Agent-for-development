import os
import json
import datetime

class ContextManager:
    def __init__(self, project_root="."):
        self.project_root = project_root
        self.context_dir = os.path.join(project_root, ".monika")
        self.context_file = os.path.join(self.context_dir, "context.json")
        self.context = self.load_context()

    def load_context(self):
        """Loads context from .monika/context.json"""
        if not os.path.exists(self.context_file):
            return {
                "project_name": "Unknown",
                "type": "generic",
                "created_at": None,
                "history": [],
                "preferences": {}
            }
        try:
            with open(self.context_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception:
            return {}

    def save_context(self):
        """Persists context to disk."""
        os.makedirs(self.context_dir, exist_ok=True)
        with open(self.context_file, 'w', encoding='utf-8') as f:
            json.dump(self.context, f, indent=2)

    def init_project_context(self, name, type_key):
        """Initializes context for a new project."""
        self.context["project_name"] = name
        self.context["type"] = type_key
        self.context["created_at"] = datetime.datetime.now().isoformat()
        self.context["history"].append({
            "timestamp": datetime.datetime.now().isoformat(),
            "action": "PROJECT_CREATED",
            "details": f"Created project '{name}' using blueprint '{type_key}'"
        })
        self.save_context()
        print(f"🧠 Context initialized for '{name}'")

    def log_activity(self, action, details):
        """Logs an activity to the history."""
        entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "action": action,
            "details": details
        }
        self.context["history"].append(entry)
        self.save_context()
    
    def set_preference(self, key, value):
        self.context["preferences"][key] = value
        self.save_context()

    def get_summary_prompt(self):
        """Returns a string summary for the LLM Prompt."""
        hist_len = len(self.context.get("history", []))
        last_action = self.context["history"][-1] if hist_len > 0 else "None"
        
        return f"""
        PROJECT CONTEXT:
        - Name: {self.context.get('project_name')}
        - Type: {self.context.get('type')}
        - Created: {self.context.get('created_at')}
        - Valid History Entries: {hist_len}
        - Last Action: {last_action}
        """

if __name__ == "__main__":
    # Test
    cm = ContextManager("./Test_Web_App")
    cm.init_project_context("Test_Web_App", "web_modern")
    cm.log_activity("FILE_EDIT", "Updated index.html title")
    print(cm.get_summary_prompt())
