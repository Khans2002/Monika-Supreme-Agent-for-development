import json
import urllib.request
import urllib.error
import sys
import os
import base64

from Context_Manager import ContextManager

# CONFIGURATION
OLLAMA_API = "http://localhost:11434/api/generate"
MODEL_NAME = "sameer_brain" # Or fallback to user's best model

class CodeGenerator:
    def __init__(self, model=MODEL_NAME):
        self.model = model
        self.system_persona = """
YOU ARE MONIKA (Supreme Intelligence Edition).
ROLE: Senior Principal Software Architect & Full-Stack Engineer.
GOAL: Write PRODUCTION-GRADE, CLEAN, SECURE, and OPTIMIZED code.

RULES:
1. NO PLACEHOLDERS. Implement full logic.
2. THINK before coding. Briefly plan the architecture if complex.
3. FOLLOW BEST PRACTICES (SOLID, DRY).
4. GENERATE ONLY CODE when asked. Do not chatter excessively.
5. If creating multiple files, use:
### RELATIVE_PATH
```language
code
```
"""

    def construct_prompt(self, task_description, context_summary, has_image=False):
        """Builds the Supreme Prompt with Context."""
        vision_note = "\n[USER HAS PROVIDED AN IMAGE/SCREENSHOT. ANALYZE IT AND FIX THE ISSUES VISIBLE.]" if has_image else ""
        return f"""
{self.system_persona}

CONTEXT AWARENESS:
{context_summary}

CURRENT TASK:
{task_description}
{vision_note}

INSTRUCTION:
Write the complete code/solution for the task above.
Ensure it integrates perfectly with the existing context.
"""

    def query_llm(self, prompt, images=None, stream=True):
        """Sends request to Ollama."""
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": stream,
            "options": {
                "temperature": 0.2, 
                "num_ctx": 8192
            }
        }
        
        if images:
            payload["images"] = images
            # Vision models often work best with "llava" or similar, 
            # but usually the main model might handle it if multimodal.
        
        try:
            req = urllib.request.Request(
                OLLAMA_API, 
                data=json.dumps(payload).encode('utf-8'),
                headers={'Content-Type': 'application/json'}
            )
            
            with urllib.request.urlopen(req) as response:
                if stream:
                    # Simple streaming handler
                    full_response = ""
                    for line in response:
                        if line:
                            try:
                                json_part = json.loads(line.decode('utf-8'))
                                chunk = json_part.get("response", "")
                                sys.stdout.write(chunk)
                                sys.stdout.flush()
                                full_response += chunk
                            except:
                                pass
                    return full_response
                else:
                    result = json.loads(response.read().decode('utf-8'))
                    return result.get("response", "")
                    
        except urllib.error.URLError:
            print("\n❌ Error: Ollama is not accessible at localhost:11434")
            return None

    def execute_task(self, project_path, task, image_path=None):
        """Main entry point for task execution."""
        # 1. Load Context
        cm = ContextManager(project_path)
        summary = cm.get_summary_prompt()
        
        # 2. Handle Image
        encoded_images = []
        if image_path:
            if os.path.exists(image_path):
                print(f"👁️  Processing Visual Input: {image_path}")
                with open(image_path, "rb") as img_file:
                    encoded_string = base64.b64encode(img_file.read()).decode('utf-8')
                    encoded_images.append(encoded_string)
            else:
                print(f"⚠️  Warning: Image path not found: {image_path}")

        # 3. Build Prompt
        print(f"🧠 Monika Thinking... (Context: {cm.context.get('project_name')})")
        prompt = self.construct_prompt(task, summary, has_image=bool(encoded_images))
        
        # 4. Generate
        response = self.query_llm(prompt, images=encoded_images)
        
        if response:
            # 5. Log to History
            log_detail = f"Generated code for task: {task}"
            if encoded_images:
                log_detail += " [WITH VISUAL INPUT]"
            cm.log_activity("CODE_GENERATION", log_detail)
            print("\n\n✅ Task Completed.")
            return response
        return None

if __name__ == "__main__":
    # Test Run
    # Assumes Test_Web_App exists from previous step
    generator = CodeGenerator()
    target_project = "./Test_Web_App"
    
    if os.path.exists(target_project):
        generator.execute_task(target_project, "Create a modern CSS reset file in src/assets/styles/reset.css")
    else:
        print("Test project not found. Run Project_Architect.py first.")
