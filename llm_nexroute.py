"""LLM plugin for the chat models served by NexRoute, an OpenAI-compatible API gateway."""

import llm
from llm.default_plugins.openai_models import AsyncChat, Chat

API_BASE = "https://nexroute.run/v1"

# The chat models of https://nexroute.run/v1/models at the time of release.
MODELS = (
    "gemma-4-26b-a4b-it",
    "gemma-sea-lion-v4-27b-it",
    "glm-4.7-flash",
    "gpt-oss-120b",
    "gpt-oss-20b",
    "granite-4.0-h-micro",
    "llama-3.3-70b-instruct-fp8-fast",
    "llama-4-scout-17b-16e-instruct",
    "phonellm-mini-alpha-2",
    "qwen2.5-coder-32b-instruct",
    "qwen3.8-27b",
)


class NexRouteChat(Chat):
    needs_key = "nexroute"
    key_env_var = "NEXROUTE_KEY"

    def __init__(self, model_name):
        super().__init__(model_id=f"nexroute/{model_name}", model_name=model_name, api_base=API_BASE)

    def __str__(self):
        return f"NexRoute: {self.model_id}"


class NexRouteAsyncChat(AsyncChat):
    needs_key = "nexroute"
    key_env_var = "NEXROUTE_KEY"

    def __init__(self, model_name):
        super().__init__(model_id=f"nexroute/{model_name}", model_name=model_name, api_base=API_BASE)

    def __str__(self):
        return f"NexRoute: {self.model_id}"


@llm.hookimpl
def register_models(register):
    for model_name in MODELS:
        register(NexRouteChat(model_name), NexRouteAsyncChat(model_name))
