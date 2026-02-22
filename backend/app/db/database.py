import os 
from dotenv import load_dotenv 
from supabase import create_client, Client


load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

def get_db() -> Client: 
    if not SUPABASE_URL or not SUPABASE_KEY:
        raise ValueError("Supabase URL and Keys must be placed in the .env file")
    
    return create_client(SUPABASE_URL, SUPABASE_KEY)

# Initialize a global client we can use throughout our app
db = get_db()