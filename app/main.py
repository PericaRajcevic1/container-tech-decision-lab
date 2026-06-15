from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from app.schemas import ScenarioRequest, ScenarioResponse
from app.decision_engine import analyze_scenario


app = FastAPI(
    title="Container Technology Decision Lab",
    description="Sustav za usporedbu i preporuku Docker, Podman ili LXC tehnologije prema scenariju.",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/", response_class=HTMLResponse)
def home():
    with open("app/static/index.html", "r", encoding="utf-8") as file:
        return file.read()


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "container-tech-decision-lab"
    }


@app.post("/analyze", response_model=ScenarioResponse)
def analyze(request: ScenarioRequest):
    result = analyze_scenario(request.description)
    return result