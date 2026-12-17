
from fastapi import FastAPI

# Create our FastAPI application
app = FastAPI()

# First route: the homepage
@app.get("/")
async def home():
    return {
        "message": "Welcome to our Real-Time Chat Application!"
    }

# Second route: check if the server is running
@app.get("/health")
async def health_check():
    return {
        "status": "OK",
        "message": "The server is running successfully!"
    }
