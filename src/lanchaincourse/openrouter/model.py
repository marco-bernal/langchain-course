from langchain_openrouter import ChatOpenRouter

# Calls the specified model from the OpenRouter platform.
def get_openrouter_model(name:str, temperature:float):
    return ChatOpenRouter(
        model=name,
        temperature=temperature)