class LLMError(Exception):
    """Base exception for LLM-related errors."""


class LLMTimeoutError(LLMError):
    """The LLM provider timed out."""


class LLMProviderError(LLMError):
    """The LLM provider returned an error or was unavailable."""


class LLMRateLimitError(LLMError):
    """The LLM provider rate limit was reached."""