from fastapi import FastAPI
import logging
from app.config import settings
from app.schemas import Citation, PolicyAnswer, PolicyQuestion

logging.basicConfig(
    level=settings.log_level,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "policy-copilot",
        "environment": settings.environment,
    }


@app.post("/api/v1/ask", response_model=PolicyAnswer)
def ask_policy_question(payload: PolicyQuestion) -> PolicyAnswer:
    logger.info(
        "Received policy question | plan_type=%s | state_code=%s",
        payload.plan_type,
        payload.state_code,
    )
    return PolicyAnswer(
        answer=f"This belongs to {payload.plan_type}",
        citations=[
            Citation(
                document_name=f"{payload.plan_type}_benefits_2026.pdf",
                page_number=12,
                snippet="Prior auth",
            )
        ],
        confidence=0.9,
    )
