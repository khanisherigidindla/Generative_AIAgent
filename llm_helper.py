from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

# Default LLM instance
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile"
)


def get_llm(temperature=0.7, max_tokens=1024):
    """Get LLM instance with custom parameters."""
    return ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.3-70b-versatile",
        temperature=temperature,
        max_tokens=max_tokens
    )


if __name__ == "__main__":
    response = llm.invoke("Two most important ingradient in samosa are ")
    print(response.content)