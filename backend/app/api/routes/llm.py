from fastapi import APIRouter, HTTPException

from app.llm.gemini_client import GeminiClient
from app.schemas.llm import PromptRequest, PromptResponse

router = APIRouter(prefix="/api/llm", tags=["llm"])


@router.post("/test-prompt", response_model=PromptResponse)
def test_prompt(payload: PromptRequest):
    """
    Manual sanity check that GEMINI_API_KEY works and GeminiClient can
    reach the API. Once Red/Blue agents exist (Week 2), they'll import
    GeminiClient directly - this endpoint is just for Day 3 verification.
    """
    try:
        client = GeminiClient()
        result = client.generate(payload.prompt)
        return PromptResponse(response=result)
    except ValueError as e:
        # missing API key - a config problem, not a server crash
        raise HTTPException(status_code=500, detail=str(e))
