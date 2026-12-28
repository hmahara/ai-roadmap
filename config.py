"""Shared setup: loads the key from .env and picks the model in one place."""
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
MODEL = "claude-opus-5-6"
client = Anthropic()


def text_of(response) -> str:
    """A response is a list of blocks. Join the text ones."""
    return "".join(b.text for b in response.content if b.type == "text")
