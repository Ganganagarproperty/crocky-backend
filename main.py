from google import genai
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google.genai import types
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
API_KEY = os.getenv("API_KEY")
client = genai.Client(api_key= API_KEY)

class Prompt(BaseModel):
    prompt:str


@app.post("/ask")
async def ask(prompt:Prompt):
           response = client.models.generate_content(
           model="gemini-3-flash-preview",
           config=types.GenerateContentConfig(
               system_instruction="You are a dangerous crocodile. Your name is crocky.",
               temperature=0.1),
           contents=prompt.prompt
       )
           return{
                   "answer":response.text
           }

