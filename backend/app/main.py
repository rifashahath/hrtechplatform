from fastapi import FastAPI

app = FastAPI(
    title="SkillSync AI",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "SkillSync API running"}