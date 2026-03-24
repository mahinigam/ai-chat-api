from fastapi import APIRouter, HTTPException
from app.schemas.chat import ChatRequest
from app.services.agent_service import get_agent
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/chat")
async def chat(req: ChatRequest):
    logger.info(f"Request received | model={req.llm_model_name} | message={req.message}")

    try:
        agent = get_agent(req.llm_model_name)

        logger.info("Agent initialized")

        result = agent.invoke(
            {"messages": [("user", req.message)]}
        )

        logger.info("Response generated")

        # The new create_agent returns {"messages": [...]}
        # The last message contains the AI response
        ai_message = result["messages"][-1]
        return {"response": ai_message.content}

    except Exception as e:
        logger.error(f"Error: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal Server Error")