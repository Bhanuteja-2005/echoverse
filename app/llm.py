import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# Load .env from project root (works wherever you run from)
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

# LangSmith tracing (optional - only if LANGCHAIN_API_KEY is set)
if os.getenv("LANGCHAIN_API_KEY"):
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_PROJECT"] = "echoverse"


def get_llm(temperature: float = 0.8):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("❌ GEMINI_API_KEY not found. Please set it in your .env file.")
    return ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        google_api_key=api_key,
        temperature=temperature,
        max_output_tokens=1024,
        top_p=0.9,
    )


def generate_text(prompt: str, temperature: float = 0.8) -> str:
    """Generate text via LangChain-wrapped Gemini — auto-traced by LangSmith if configured."""
    llm = get_llm(temperature)
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content
