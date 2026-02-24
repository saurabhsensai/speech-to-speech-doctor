import os 
from openai import AsyncOpenAI
from dotenv import load_dotenv


load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

async def translate_medical_text(text: str, sender_role: str)->str:
    target_language = "Spanish" if sender_role == "docotor" else "English"
    
    system_promt = f"""
    You are a highly accurate medical translator. 
    Translate the following input text into {target_language}. 
    Ensure medical terms are translated accurately but remain understandable.
    Return ONLY the translated text, nothing else.
    """
    
    try:
        response = await client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": system_promt},
                {"role": "user", "content": text}
            ],
            temperature=0.2
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Translation error: {e}")
        return "Error: Could not translate message."