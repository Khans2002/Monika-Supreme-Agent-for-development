import os
import json
import datetime

class FeedbackManager:
    def __init__(self, knowledge_path="knowledge/learned_rules.json"):
        self.knowledge_path = knowledge_path
        self.rules = self.load_rules()

    def load_rules(self):
        """Loads learned lessons."""
        if not os.path.exists(self.knowledge_path):
            return {"rules": []}
        try:
            with open(self.knowledge_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {"rules": []}

    def save_rules(self):
        """Persists lessons."""
        os.makedirs(os.path.dirname(self.knowledge_path), exist_ok=True)
        with open(self.knowledge_path, 'w', encoding='utf-8') as f:
            json.dump(self.rules, f, indent=2)

    def learn_from_interaction(self, task, error_msg, successful_solution):
        """
        The Core Learning Step.
        Converts a 'Failure -> Fix' cycle into a permanent Rule.
        """
        print(f"🤔 Reflecting on error: {error_msg}...")
        
        # In a full LLM loop, we'd ask: "What determines this fix?"
        # Here, we store the raw lesson.
        
        new_rule = {
            "id": len(self.rules["rules"]) + 1,
            "timestamp": datetime.datetime.now().isoformat(),
            "trigger_keywords": task.split()[:5], # Naive trigger for now
            "context": task,
            "issue": error_msg,
            "solution": successful_solution,
            "guideline": f"When encountering '{error_msg}', apply: {successful_solution}"
        }
        
        self.rules["rules"].append(new_rule)
        self.save_rules()
        print(f"💡 New Rule Learned: {new_rule['guideline']}")

    def get_relevant_rules(self, task):
        """
        Retrieves rules relevant to the current task to prevent repeat errors.
        """
        relevant = []
        task_lower = task.lower()
        
        for rule in self.rules["rules"]:
            # Naive keyword matching
            # (In Supreme V2, we use Vector Search)
            matches = 0
            for word in rule["trigger_keywords"]:
                if word.lower() in task_lower:
                    matches += 1
            
            if matches > 0 or rule["issue"].lower() in task_lower:
                relevant.append(rule["guideline"])
                
        return relevant

if __name__ == "__main__":
    # Test
    fm = FeedbackManager()
    
    # 1. Simulate a failure
    task = "Install python dependencies"
    error = "pip not found"
    fix = "Use pip3 instead of pip on Mac"
    
    fm.learn_from_interaction(task, error, fix)
    
    # 2. Simulate next run
    print("\n--- Next Run ---")
    rules = fm.get_relevant_rules("Install python package")
    print("Injected Rules:", rules)
