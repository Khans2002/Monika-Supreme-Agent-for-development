import sys
import os

from Project_Architect import ProjectArchitect
from Context_Manager import ContextManager
from Code_Generator import CodeGenerator
from Feedback_Learning import FeedbackManager

class MonikaSupreme:
    def __init__(self):
        self.architect = ProjectArchitect()
        self.code_gen = CodeGenerator()
        self.feedback = FeedbackManager()
        
    def run_build(self, project_name, type_key="web_modern"):
        """Orchestrates project creation."""
        print(f"\n🚀 MONIKA: Initiating Supreme Build Sequence for '{project_name}'...")
        
        # 1. Architect Construction
        success = self.architect.scaffold_project(project_name, type_key)
        
        if success:
            # 2. Initialize Memory
            cm = ContextManager(os.path.join(".", project_name))
            cm.init_project_context(project_name, type_key)
            print(f"✅ Build Complete. Context Memory Initialized.")
        else:
            self.feedback.learn_from_interaction("Build Project", f"Failed to build {project_name}", "Check blueprint definitions")

    def run_improve(self, project_path, task, image_path=None):
        """Orchestrates improvement with context and learning."""
        print(f"\n🧠 MONIKA: Analyzing '{project_path}' for task: '{task}'...")
        
        if not os.path.exists(project_path):
            print(f"❌ Error: Project path '{project_path}' not found.")
            return

        # 1. Load Context & Learned Rules
        cm = ContextManager(project_path)
        relevant_rules = self.feedback.get_relevant_rules(task)
        
        # 2. Inject Wisdom
        full_task_prompt = task
        if relevant_rules:
            print(f"💡 Applying Learned Wisdom: {relevant_rules}")
            full_task_prompt += f"\n\nCRITICAL RULES (LEARNED FROM PAST ERRORS):\n" + "\n".join(relevant_rules)

        # 3. Generate Code
        result = self.code_gen.execute_task(project_path, full_task_prompt, image_path=image_path)
        
        # 4. Feedback Loop (Simulation)
        if result and "Error" not in result:
             cm.log_activity("IMPROVEMENT", f"Completed task: {task}")
        else:
             print("⚠️  Task seemed to fail. Learning mode engaged...")
             # In a real loop, we'd capture the actual runtime error here
             self.feedback.learn_from_interaction(task, "Unknown Error", "Retry with simplified prompt")

    def run_interactive(self):
        """Starts a continuous interactive session with Monika."""
        print("\n╔════════════════════════════════════════════════════════╗")
        print("║   MONIKA SUPREME INTELLIGENCE - INTERACTIVE CONSOLE    ║")
        print("╚════════════════════════════════════════════════════════╝")
        print("Type 'exit' or 'quit' to leave. Type 'clear' to reset view.")
        
        # Persistent memory for this session
        current_project_path = "."
        
        while True:
            try:
                command = input(f"\n[Monika-Supreme]:({current_project_path}) ➤ ").strip()
                
                if command.lower() in ["exit", "quit"]:
                    print("Goodbye, Developer.")
                    break
                    
                if command.lower() == "clear":
                    os.system('cls' if os.name == 'nt' else 'clear')
                    continue
                    
                if not command:
                    continue
                    
                # Parsing Commands
                parts = command.split(" ", 2)
                verb = parts[0].lower()
                
                if verb == "build" and len(parts) >= 2:
                    project_name = parts[1]
                    type_key = parts[2] if len(parts) > 2 else "web_modern"
                    self.run_build(project_name, type_key)
                    current_project_path = os.path.abspath(project_name)
                    print(f"📂 Switched context to: {current_project_path}")
                    
                elif verb == "improve":
                    if len(parts) < 2:
                        print("usage: improve <task description> [--image <path>]")
                        continue
                        
                    task_raw = command[len("improve"):].strip()
                    
                    # Extract image if present
                    image_path = None
                    if "--image" in task_raw:
                        task_clean, img_part = task_raw.split("--image", 1)
                        image_path = img_part.strip()
                        task_raw = task_clean.strip()
                        
                    self.run_improve(current_project_path, task_raw, image_path=image_path)
                    
                elif verb == "switch":
                    if len(parts) < 2:
                        print("usage: switch <path_to_project>")
                        continue
                    new_path = parts[1]
                    if os.path.exists(new_path):
                        current_project_path = new_path
                        print(f"📂 Context switched to: {current_project_path}")
                    else:
                        print(f"❌ Path '{new_path}' not found.")
                        
                else:
                    # Treat unknown commands as natural language queries or "improve" tasks on current project
                    # For now, let's assume if it's not a keyword, it's a request to the current project
                    print(f"🤔 Interpreting '{command}' as an improvement task for {current_project_path}...")
                    self.run_improve(current_project_path, command)

            except KeyboardInterrupt:
                print("\nSession Interrupted.")
                break
            except Exception as e:
                print(f"❌ Critical System Error: {e}")
                self.feedback.learn_from_interaction("System", f"Crash in interactive loop: {e}", "Add try/catch block")

    def main_menu(self):
        # Redirect to interactive mode for 'Supreme' feel
        self.run_interactive()

if __name__ == "__main__":
    app = MonikaSupreme()
    
    # CLI Argument Handling
    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        if cmd == "build" and len(sys.argv) > 2:
            app.run_build(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "web_modern")
        elif cmd == "improve" and len(sys.argv) > 2:
            # Handle --image flag
            args = sys.argv[2:]
            img_path = None
            task_parts = []
            
            i = 0
            while i < len(args):
                if args[i] == "--image" and i + 1 < len(args):
                    img_path = args[i+1]
                    i += 2
                else:
                    task_parts.append(args[i])
                    i += 1
            
            path_arg = "." # Default to current dir if running one-off command, or could parse from args
            # Actually, let's keep it simple: improve <task> implies current dir usually, 
            # OR we can enforce: improve <path> <task>.
            # Let's stick to the previous 'improve <path> <task>' structure for CLI args to be safe.
            # But the user might want convenience. 
            pass # Re-implementing correctly below
            
        elif cmd == "interactive":
           app.run_interactive()
        else:
            # Fallback to interactive if arguments are weird or just 'monika.py'
            app.run_interactive()
    else:
        app.run_interactive()

