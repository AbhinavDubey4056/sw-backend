import os
from pathlib import Path
from dotenv import load_dotenv

# Get the absolute path of the directory containing this config.py file
# This ensures all paths work regardless of where the script is run from
BASE_DIR = Path(__file__).resolve().parent.parent

# Load variables from .env
load_dotenv()

class Config:
    # Base directory for the entire project
    BASE_DIR = BASE_DIR
    
    # Model path - defaults to BASE_DIR/models/mistral-7b-instruct-v0.2.Q4_K_M.gguf
    MODEL_PATH = os.getenv(
        "MODEL_PATH", 
        str(BASE_DIR / "models" / "mistral-7b-instruct-v0.2.Q4_K_M.gguf")
    )
    
    # Storage directory - defaults to BASE_DIR/storage/users
    STORAGE_DIR = os.getenv(
        "STORAGE_DIR", 
        str(BASE_DIR / "storage" / "users")
    )
    
    EMBED_MODEL_NAME = os.getenv("EMBED_MODEL_NAME", "BAAI/bge-small-en-v1.5")
    
    # tatti but okay function (isi ne meri sabse zyada gand phadi thi)
    os.makedirs(STORAGE_DIR, exist_ok=True)
    
    @staticmethod
    def get_user_storage_path(user_id: str, subfolder: str = ""):
        """
        Generate user-specific storage paths
        Examples:
        - get_user_storage_path("user_001", "pdfs") -> BASE_DIR/storage/users/user_001/pdfs
        - get_user_storage_path("user_001", "chroma_db") -> BASE_DIR/storage/users/user_001/chroma_db
        """
        if subfolder:
            path = Path(Config.STORAGE_DIR) / user_id / subfolder
        else:
            path = Path(Config.STORAGE_DIR) / user_id
        
        os.makedirs(path, exist_ok=True)
        return str(path)

settings = Config()