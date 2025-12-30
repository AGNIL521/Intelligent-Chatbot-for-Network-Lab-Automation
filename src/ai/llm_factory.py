from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

def get_llm(llm_config: dict):
    """
    Factory function to return the configured LLM instance.
    """
    provider = llm_config.get("provider", "OpenAI")
    
    if provider == "OpenAI":
        return ChatOpenAI(
            model=llm_config.get("model", "gpt-4o"),
            temperature=0,
            api_key=llm_config.get("api_key")
        )
    elif provider == "Ollama":
        return ChatOllama(
            base_url=llm_config.get("base_url", "http://localhost:11434"),
            model=llm_config.get("model", "llama3"),
            temperature=0
        )
    else:
        raise ValueError(f"Unsupported provider: {provider}")
