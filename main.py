from fastapi import FastAPI

app = FastAPI(title="Task Tracker API")


@app.get("/")
def home():
    return {"message": "Task Tracker API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}