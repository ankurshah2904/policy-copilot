from fastapi import FastAPI

from app.schemas import Citation, PolicyAnswer, PolicyQuestion

app = FastAPI(
    title="Healthcare AI Policy & Data Copilot",
    version="0.1.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "policy-copilot"}


@app.post("/api/v1/ask", response_model=PolicyAnswer)
def ask_policy_question(payload: PolicyQuestion) -> PolicyAnswer:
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
