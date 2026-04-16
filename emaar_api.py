from fastapi import FastAPI
import uvicorn

app = FastAPI(title="Al-Munaffidh Dynamic Intelligence")

# This now acts as a dynamic data router
@app.get("/market-intel/{company_name}")
def get_intel(company_name: str):
    # In a full setup, your CrewAI agents would run here. 
    # For the UI test, we generate professional mock data for any company.
    return {
        "company": company_name.upper(),
        "status": "Active Analysis",
        "market_data": {
            "performance": "High Alpha",
            "risk_score": "Low",
            "forecast_growth": "22.5%",
            "sentiment": "Bullish"
        },
        "ai_insight": f"Al-Munaffidh detects strong buy signals for {company_name} based on 2026 backlog."
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)