import logging

from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI

from app.core.config import GROQ_API_KEY, GOOGLE_API_KEY, DEFAULT_MODEL, DEFAULT_TEMPERATURE
from app.tools.search_tool import get_search_tool

logger = logging.getLogger(__name__)

OLLAMA_MODELS = {
    "llama3", "llama3:8b",
    "llama3.1", "llama3.1:8b",
    "qwen2.5-coder:7b",
    "deepseek-coder:6.7b",
}

GROQ_MODELS = {
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "mixtral-8x7b-32768",
    "gemma2-9b-it",
    "meta-llama/llama-4-scout-17b-16e-instruct",
}

SYSTEM_PROMPT = (
    "You are a helpful AI assistant with access to a web search tool. "
    "When the user asks about current events, news, real-time data, or anything "
    "you are unsure about, USE the Search tool to find the answer. "
    "When you receive search results, ALWAYS use them to form your response. "
    "Summarize the key information and cite sources. "
    "Never say you cannot access real-time data if you have a search tool available."
)


def _create_llm(model_name: str):
    """Create the appropriate LLM instance based on model name.

    Supports explicit provider prefixes (groq:, ollama:, gemini:)
    or auto-detection by known model name.
    """
    # Explicit prefix overrides
    if model_name.startswith("ollama:"):
        model = model_name.removeprefix("ollama:")
        logger.info("Using Ollama: %s", model)
        return ChatOllama(model=model, temperature=DEFAULT_TEMPERATURE)

    if model_name.startswith("groq:"):
        model = model_name.removeprefix("groq:")
        logger.info("Using Groq: %s", model)
        return ChatGroq(model=model, temperature=DEFAULT_TEMPERATURE, api_key=GROQ_API_KEY)

    if model_name.startswith("gemini:"):
        model = model_name.removeprefix("gemini:")
        logger.info("Using Gemini: %s", model)
        return ChatGoogleGenerativeAI(
            model=model, temperature=DEFAULT_TEMPERATURE, google_api_key=GOOGLE_API_KEY
        )

    # Auto-detect by model name
    if model_name in OLLAMA_MODELS:
        logger.info("Using Ollama: %s", model_name)
        return ChatOllama(model=model_name, temperature=DEFAULT_TEMPERATURE)

    if model_name in GROQ_MODELS:
        logger.info("Using Groq: %s", model_name)
        return ChatGroq(model=model_name, temperature=DEFAULT_TEMPERATURE, api_key=GROQ_API_KEY)

    # Fallback to Gemini
    logger.info("Using Gemini (fallback): %s", model_name)
    return ChatGoogleGenerativeAI(
        model=model_name, temperature=DEFAULT_TEMPERATURE, google_api_key=GOOGLE_API_KEY
    )


def get_agent(model_name: str = DEFAULT_MODEL):
    """Build and return a LangChain agent with web search capability."""
    logger.info("Initializing model: %s", model_name)

    llm = _create_llm(model_name)
    tools = [get_search_tool()]

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=SYSTEM_PROMPT,
    )

    logger.info("Agent ready")
    return agent