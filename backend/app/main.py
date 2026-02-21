from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="Doctor Patient Translation API",
    description="Backend for real-time medical translation and summarization.",
    version="1.0.0"
)


app.add_middleware(
    CORSMiddleware, 
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"], 
)


@app.get('/')
def health_check():
    return {"Status": "Healthy", "message": "Doctor-Patient API is running"}