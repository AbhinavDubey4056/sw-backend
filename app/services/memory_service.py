import json
import os
from app.config import settings

class MemoryService:
    def __init__(self, user_id: str):
        # Use centralized path bc 
        user_storage = settings.get_user_storage_path(user_id)
        self.path = os.path.join(user_storage, "chat_history.json")

    def save_chat(self, role: str, content: str):
        history = self.get_history()
        history.append({"role": role, "content": content})
        with open(self.path, "w") as f:
            json.dump(history, f, indent=2)

    def get_history(self):
        if not os.path.exists(self.path):
            return []
        with open(self.path, "r") as f:
            return json.load(f)
    
    def clear_history(self):
        """Clear all chat history for the user"""
        if os.path.exists(self.path):
            os.remove(self.path)