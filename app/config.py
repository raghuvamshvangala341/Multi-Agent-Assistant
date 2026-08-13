from dotenv import load_dotenv
import os

load_dotenv()

# --------------------------------------------------
# Groq Configuration
# --------------------------------------------------

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "llama-3.3-70b-versatile",
)

# --------------------------------------------------
# Tavily
# --------------------------------------------------

TAVILY_API_KEY = os.getenv(
    "TAVILY_API_KEY",
)

# --------------------------------------------------
# LLM Configuration
# --------------------------------------------------

TEMPERATURE = float(
    os.getenv(
        "TEMPERATURE",
        "0.0",
    )
)

# --------------------------------------------------
# Application
# --------------------------------------------------

APP_NAME = os.getenv(
    "APP_NAME",
    "Multi Agent Research Assistant",
)

DEBUG = os.getenv(
    "DEBUG",
    "False",
).lower() == "true"