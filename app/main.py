from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import get_settings
from app.middleware.rate_limit import limiter
from app.auth.routes import router as auth_router
from app.jobs.routes import router as jobs_router
from app.ai.routes import router as ai_router
from app.applications.routes import router as apps_router
from app.analytics.routes import router as analytics_router

settings = get_settings()
app = FastAPI(title="AI Job Hunter", version="1.0.0", debug=settings.debug)
app.state.limiter = limiter

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

app.include_router(auth_router, prefix=settings.api_v1_prefix)
app.include_router(jobs_router, prefix=settings.api_v1_prefix)
app.include_router(ai_router, prefix=settings.api_v1_prefix)
app.include_router(apps_router, prefix=settings.api_v1_prefix)
app.include_router(analytics_router, prefix=settings.api_v1_prefix)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
