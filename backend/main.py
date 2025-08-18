from fastapi import FastAPI, HTTPException

import json
from backend.llm.llm_service import generate_horoscope, answer_question 
from backend.schemas.astroscehmas import HoroscopeResponse,BirthDetails,AskRequest,AskResponse

app = FastAPI(title="AI Astrologer")


@app.get('/')
def root():
    return {"message":"Welcome to AI Astrology"}

@app.get('/health')
def health():
    return {"status":"ok"}

@app.post("/predict", response_model=HoroscopeResponse)
def predict_horoscope(details: BirthDetails):
    try:
        llm_response = generate_horoscope(details)

        return HoroscopeResponse(
            name=details.name,
            zodiac=llm_response.get("zodiac", "Unknown"),
            traits=llm_response.get("traits", "No traits found"),
            lucky_color=llm_response.get("lucky_color", "Unknown"),
            lucky_number=llm_response.get("lucky_number", 0),
            time_influence=llm_response.get("time_influence", "Not available"),
            place=details.place_of_birth
        )
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Horoscope generation failed: {str(e)}"
        )


@app.post("/ask", response_model=AskResponse)
def ask_question(req: AskRequest):
    try:
        llm_response = answer_question(req)
        return AskResponse(answer=llm_response)
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Question answering failed: {str(e)}"
        )
