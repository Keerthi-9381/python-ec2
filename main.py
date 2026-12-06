from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from EC2, deployed by Jenkins!"}

@app.get("/health")
def health():
    return {"status": "ok"}