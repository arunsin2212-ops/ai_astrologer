import os
import json
from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from backend.schemas.astroscehmas import BirthDetails, AskRequest

load_dotenv()

HF_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")

model = HuggingFaceEndpoint(
    repo_id="meta-llama/Meta-Llama-3-8B-Instruct",
    task="conversational",
    huggingfacehub_api_token=HF_API_TOKEN,
    max_new_tokens=500,
    temperature=0.6
)

llm = ChatHuggingFace(llm=model)

horoscope_prompt = PromptTemplate(
    input_variables=["name", "date_of_birth", "time_of_birth", "place_of_birth"],
    template="""
You are an expert astrologer. 
Generate a horoscope ONLY in valid JSON format without explanations.

User details:
Name: {name}
Date of Birth: {date_of_birth}
Time of Birth: {time_of_birth}
Place of Birth: {place_of_birth}

Respond strictly in this JSON schema:
{{
  "zodiac": "string",
  "traits": {{
    "positive": ["string"],
    "negative": ["string"]
  }},
  "lucky_color": "string",
  "lucky_number": integer,
  "time_influence": "string"
}}
"""
)



ask_prompt = PromptTemplate(
    input_variables=["name", "date_of_birth", "time_of_birth", "place_of_birth", "question"],
    template="""
You are an expert astrologer. 
User details:
Name: {name}
Date of Birth: {date_of_birth}
Time of Birth: {time_of_birth}
Place of Birth: {place_of_birth}

User's Question: {question}

Give a clear astrology-based answer in 4-6 sentences.
"""
)

def generate_horoscope(details: BirthDetails) -> dict:
    parser = StrOutputParser()
    chain = horoscope_prompt | llm | parser

    llm_output = chain.invoke({
        "name": details.name,
        "date_of_birth": str(details.date_of_birth),
        "time_of_birth": str(details.time_of_birth),
        "place_of_birth": details.place_of_birth
    })

    try:
        return json.loads(llm_output)
    except Exception:
        return {
            "zodiac": "Unknown",
            "traits": llm_output,
            "lucky_color": "Unknown",
            "lucky_number": 0,
            "time_influence": "Not available"
        }

def answer_question(req: AskRequest) -> str:
    parser = StrOutputParser()
    chain = ask_prompt | llm | parser

    return chain.invoke({
        "name": req.name,
        "date_of_birth": str(req.date_of_birth),
        "time_of_birth": str(req.time_of_birth),
        "place_of_birth": req.place_of_birth,
        "question": req.question
    })
