from llama_index.llms.llama_cpp import LlamaCPP
from llama_index.llms.llama_cpp.llama_utils import (
    messages_to_prompt,
    completion_to_prompt,
)
from app.config import settings
from app.utils.logger import log

def get_llm():
    log.info(f"Loading Mistral model from: {settings.MODEL_PATH}")
    
    return LlamaCPP(
        model_path=settings.MODEL_PATH,
        temperature=0.1,
        max_new_tokens=512,
        context_window=8192,
        # model_kwargs: n_gpu_layers=-1 utilizes Mac Metal acceleration
        model_kwargs={"n_gpu_layers": -1},
        # Proper formatting for Mistral-7B-Instruct
        messages_to_prompt=messages_to_prompt,
        completion_to_prompt=completion_to_prompt,
        verbose=False,
    )