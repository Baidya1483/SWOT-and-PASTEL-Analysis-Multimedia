from fastapi import FastAPI
from pydantic import BaseModel
from backend.analysis_engine import StrategicAnalysisEngine

app = FastAPI(title="Strategic SWOT+PESTEL Core API")
engine = StrategicAnalysisEngine()

class AnalysisRequest(BaseModel):
    company_name: str
    industry_sector: str

@app.post("/api/analyze")
def run_strategic_audit(req: AnalysisRequest):
    raw_analysis = engine.generate_swot_pestel(req.company_name, req.industry_sector)
    metrics = engine.calculate_risk_profile(raw_analysis)
    return {
        "company": req.company_name,
        "industry": req.industry_sector,
        "matrix_data": raw_analysis,
        "telemetry": metrics
    }