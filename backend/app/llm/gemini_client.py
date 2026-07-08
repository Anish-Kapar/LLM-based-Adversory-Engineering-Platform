import logging
import time

from google import genai
from google.genai import errors as genai_errors

from app.config import settings

logger = logging.getLogger(__name__)


class GeminiClient:
    """
    Thin wrapper around the Gemini SDK. Nothing else in the codebase should
    import `google.genai` directly - agents just call `.generate(...)` on
    this class. Reason: Google already changed this SDK once
    (google-generativeai -> google-genai). If it changes again, we only
    fix it in this one file instead of in every agent.
    """

    def __init__(self, model: str = "gemini-2.5-flash", max_retries: int = 3):
        if not settings.gemini_api_key:
            raise ValueError("GEMINI_API_KEY is not set - check your .env file")

        self._client = genai.Client(api_key=settings.gemini_api_key)
        self.model = model
        self.max_retries = max_retries

    def generate(self, prompt: str, system_instruction: str | None = None) -> str:
        """
        Sends one prompt, returns the text response.

        Retries on rate-limit errors (HTTP 429) with exponential backoff -
        the free tier throttles fairly aggressively, and without this a
        single 429 would crash an agent's entire turn mid-simulation.
        Non-429 errors (bad API key, invalid model name, etc.) are raised
        immediately since retrying won't fix them.
        """
        config = {"system_instruction": system_instruction} if system_instruction else None

        for attempt in range(1, self.max_retries + 1):
            try:
                response = self._client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                    config=config,
                )
                return response.text

            except genai_errors.APIError as e:
                is_rate_limited = getattr(e, "code", None) == 429
                if is_rate_limited and attempt < self.max_retries:
                    wait_seconds = 2 ** attempt  # 2s, then 4s, then 8s
                    logger.warning(
                        f"Gemini rate-limited (attempt {attempt}/{self.max_retries}), "
                        f"retrying in {wait_seconds}s"
                    )
                    time.sleep(wait_seconds)
                    continue

                logger.error(f"Gemini call failed (code={getattr(e, 'code', '?')}): {e}")
                raise

        raise RuntimeError("Gemini call failed after all retries")
